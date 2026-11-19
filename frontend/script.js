"use strict";

document.addEventListener("DOMContentLoaded", () => {

    // -----------------------------------------
    // 1. HTML ELEMENTS
    // -----------------------------------------

    const form = document.getElementById("location-form");
    const latitudeInput = document.getElementById("latitude");
    const longitudeInput = document.getElementById("longitude");
    const analyzeButton = document.getElementById("analyze-button");

    const errorMessage = document.getElementById("error-message");
    const loadingMessage = document.getElementById("loading-message");

    const resultsPlaceholder = document.getElementById("results-placeholder");
    const resultsContent = document.getElementById("results-content");

    const coordinateValue = document.getElementById("coordinate-value");
    const radianceValue = document.getElementById("radiance-value");
    const categoryValue = document.getElementById("category-value");
    const pixelsValue = document.getElementById("pixels-value");
    const resultNote = document.getElementById("result-note");
    const resultStatus = document.getElementById("result-status");

    const canvas = document.getElementById("radiance-map");
    const caption = document.getElementById("raster-caption");

    const numberFormat = new Intl.NumberFormat("en-IN", {
        maximumFractionDigits: 3
    });


    // -----------------------------------------
    // 2. LOADING AND ERROR HANDLING
    // -----------------------------------------

    function setLoading(isLoading) {

        if (analyzeButton) {
            analyzeButton.disabled = isLoading;

            analyzeButton.querySelector(".button-label").textContent =
                isLoading ? "Analyzing..." : "Analyze Location";
        }

        if (loadingMessage) {
            loadingMessage.hidden = !isLoading;
        }
    }

    function showError(message) {

        if (errorMessage) {
            errorMessage.textContent = message;
            errorMessage.hidden = false;
        }

        if (resultStatus) {
            resultStatus.textContent = "ERROR";
        }
    }

    function clearError() {

        if (errorMessage) {
            errorMessage.textContent = "";
            errorMessage.hidden = true;
        }
    }


    // -----------------------------------------
    // 3. HEATMAP COLOUR SYSTEM
    // -----------------------------------------

    function getHeatColor(value, minimum, maximum) {

        const stops = [
            [0.00, [20, 43, 105]],
            [0.20, [8, 127, 189]],
            [0.40, [33, 198, 189]],
            [0.60, [216, 230, 75]],
            [0.80, [255, 157, 32]],
            [1.00, [233, 75, 37]]
        ];

        let intensity = (value - minimum) / (maximum - minimum);

        intensity = Math.max(0, Math.min(1, intensity));

        for (let i = 0; i < stops.length - 1; i++) {

            const current = stops[i];
            const next = stops[i + 1];

            if (intensity >= current[0] && intensity <= next[0]) {

                const t =
                    (intensity - current[0]) /
                    (next[0] - current[0]);

                return [
                    Math.round(
                        current[1][0] +
                        t * (next[1][0] - current[1][0])
                    ),

                    Math.round(
                        current[1][1] +
                        t * (next[1][1] - current[1][1])
                    ),

                    Math.round(
                        current[1][2] +
                        t * (next[1][2] - current[1][2])
                    )
                ];
            }
        }

        return [233, 75, 37];
    }


    // -----------------------------------------
    // 4. BILINEAR INTERPOLATION
    // -----------------------------------------

    function interpolateGrid(grid, x, y) {

        const rows = grid.length;
        const cols = grid[0].length;

        const x0 = Math.floor(x);
        const y0 = Math.floor(y);

        const x1 = Math.min(x0 + 1, cols - 1);
        const y1 = Math.min(y0 + 1, rows - 1);

        const tx = x - x0;
        const ty = y - y0;

        const q11 = grid[y0][x0];
        const q21 = grid[y0][x1];
        const q12 = grid[y1][x0];
        const q22 = grid[y1][x1];

        const samples = [
            [q11, (1 - tx) * (1 - ty)],
            [q21, tx * (1 - ty)],
            [q12, (1 - tx) * ty],
            [q22, tx * ty]
        ];

        let weightedSum = 0;
        let totalWeight = 0;

        for (const [value, weight] of samples) {

            if (Number.isFinite(value) && value >= 0) {
                weightedSum += value * weight;
                totalWeight += weight;
            }
        }

        if (totalWeight === 0) {
            return null;
        }

        return weightedSum / totalWeight;
    }


    // -----------------------------------------
    // 5. DRAW SMOOTH HEATMAP
    // -----------------------------------------

    function drawRadianceMap(grid, center) {

        if (!canvas || !caption) {
            console.error("Heatmap canvas not found.");
            return;
        }

        const ctx = canvas.getContext("2d");

        if (!ctx) {
            caption.textContent = "Unable to create heatmap.";
            return;
        }

        if (!Array.isArray(grid) || grid.length === 0) {

            ctx.clearRect(0, 0, canvas.width, canvas.height);

            caption.textContent =
                "No satellite grid received from the backend.";

            console.error("Invalid grid:", grid);
            return;
        }

        const rows = grid.length;

        const cols = Math.max(
            ...grid.map(row =>
                Array.isArray(row) ? row.length : 0
            )
        );

        if (cols === 0) {
            caption.textContent = "Invalid satellite grid.";
            return;
        }

        const values = grid.flat().filter(
            value =>
                typeof value === "number" &&
                Number.isFinite(value) &&
                value >= 0
        );

        if (values.length === 0) {

            ctx.clearRect(0, 0, canvas.width, canvas.height);

            caption.textContent =
                "No valid radiance measurements found.";

            return;
        }

        // Calculate local colour range.

        const sorted = [...values].sort((a, b) => a - b);

        const percentileIndex = Math.floor(
            (sorted.length - 1) * 0.95
        );

        const maximum = Math.max(
            sorted[percentileIndex],
            0.001
        );

        const minimum = 0;

        // Create a normalized grid.

        const normalizedGrid = grid.map(row =>
            row.map(value => {

                if (
                    typeof value === "number" &&
                    Number.isFinite(value) &&
                    value >= 0
                ) {
                    return value;
                }

                return null;
            })
        );

        // Draw at a higher resolution than the original 11x11 grid.

        const resolution = 660;

        canvas.width = resolution;
        canvas.height = resolution;

        const image = ctx.createImageData(
            resolution,
            resolution
        );

        const pixels = image.data;

        for (let py = 0; py < resolution; py++) {

            const gridY =
                (py / (resolution - 1)) * (rows - 1);

            for (let px = 0; px < resolution; px++) {

                const gridX =
                    (px / (resolution - 1)) * (cols - 1);

                const value = interpolateGrid(
                    normalizedGrid,
                    gridX,
                    gridY
                );

                const index =
                    (py * resolution + px) * 4;

                if (value === null) {

                    pixels[index] = 25;
                    pixels[index + 1] = 32;
                    pixels[index + 2] = 45;
                    pixels[index + 3] = 255;

                    continue;
                }

                const color = getHeatColor(
                    value,
                    minimum,
                    maximum
                );

                pixels[index] = color[0];
                pixels[index + 1] = color[1];
                pixels[index + 2] = color[2];
                pixels[index + 3] = 255;
            }
        }

        ctx.putImageData(image, 0, 0);


        // -----------------------------------------
        // SELECTED LOCATION MARKER
        // -----------------------------------------

        if (
            center &&
            Number.isInteger(center.row) &&
            Number.isInteger(center.col) &&
            center.row >= 0 &&
            center.row < rows &&
            center.col >= 0 &&
            center.col < cols
        ) {

            const cellWidth = resolution / cols;
            const cellHeight = resolution / rows;

            const x =
                (center.col + 0.5) * cellWidth;

            const y =
                (center.row + 0.5) * cellHeight;

            // Outer marker.

            ctx.beginPath();

            ctx.arc(
                x,
                y,
                10,
                0,
                Math.PI * 2
            );

            ctx.strokeStyle = "#ffffff";
            ctx.lineWidth = 3;
            ctx.stroke();

            // Inner marker.

            ctx.beginPath();

            ctx.arc(
                x,
                y,
                3,
                0,
                Math.PI * 2
            );

            ctx.fillStyle = "#ffffff";
            ctx.fill();
        }


        // -----------------------------------------
        // CAPTION
        // -----------------------------------------

        caption.textContent =
            `${rows} × ${cols} original satellite pixels | ` +
            `${values.length} valid measurements | ` +
            `Display interpolated for visual continuity. ` +
            `Colour range: 0–${maximum.toFixed(3)} nW/cm²/sr. ` +
            `Blue indicates lower radiance; yellow and red indicate higher radiance.`;
    }


    // -----------------------------------------
    // 6. DISPLAY ANALYSIS RESULTS
    // -----------------------------------------

    function renderResult(data) {

        const latitude = Number(data.latitude);
        const longitude = Number(data.longitude);
        const radiance = Number(data.average_radiance);
        const pixels = Number(data.valid_pixels);

        if (
            !Number.isFinite(latitude) ||
            !Number.isFinite(longitude) ||
            !Number.isFinite(radiance) ||
            !Number.isFinite(pixels)
        ) {
            throw new Error(
                "The backend returned incomplete or invalid results."
            );
        }

        coordinateValue.textContent =
            `${latitude.toFixed(4)}°, ${longitude.toFixed(4)}°`;

        radianceValue.textContent =
            numberFormat.format(radiance);

        categoryValue.textContent =
            String(data.category ?? "Unavailable");

        pixelsValue.textContent =
            numberFormat.format(pixels);


        // Display scientific notes.

        const notes = [];

        if (data.coverage) {
            notes.push(`Dataset coverage: ${data.coverage}.`);
        }

        if (data.note) {
            notes.push(data.note);
        }

        resultNote.textContent = notes.join(" ");


        // Draw heatmap.

        drawRadianceMap(
            data.radiance_grid,
            data.grid_center
        );


        // Show results.

        resultsPlaceholder.hidden = true;
        resultsContent.hidden = false;

        resultStatus.textContent = "COMPLETE";

        document.getElementById("results").scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

        console.log("AstroGuide analysis:", data);
    }


    // -----------------------------------------
    // 7. FORM SUBMISSION
    // -----------------------------------------

    if (!form) {
        console.error("Location form not found.");
        return;
    }

    form.addEventListener("submit", async event => {

        event.preventDefault();

        clearError();

        const latitudeText = latitudeInput.value.trim();
        const longitudeText = longitudeInput.value.trim();

        if (!latitudeText || !longitudeText) {
            showError("Please enter both latitude and longitude.");
            return;
        }

        const latitude = Number(latitudeText);
        const longitude = Number(longitudeText);

        if (
            !Number.isFinite(latitude) ||
            latitude < -90 ||
            latitude > 90
        ) {
            showError(
                "Latitude must be between -90 and 90."
            );
            return;
        }

        if (
            !Number.isFinite(longitude) ||
            longitude < -180 ||
            longitude > 180
        ) {
            showError(
                "Longitude must be between -180 and 180."
            );
            return;
        }

        setLoading(true);

        try {

            const params = new URLSearchParams({
                latitude: String(latitude),
                longitude: String(longitude)
            });

            const response = await fetch(
                `/api/analyze?${params.toString()}`
            );

            let data;

            try {
                data = await response.json();
            } catch {
                throw new Error(
                    "The server returned an unreadable response."
                );
            }

            if (!response.ok) {
                throw new Error(
                    data.detail ||
                    `Analysis failed (HTTP ${response.status}).`
                );
            }

            renderResult(data);

        } catch (error) {

            console.error(
                "AstroGuide error:",
                error
            );

            showError(
                error instanceof Error
                    ? error.message
                    : "Something went wrong. Please try again."
            );

        } finally {

            setLoading(false);

        }

    });

    console.log("AstroGuide frontend initialized.");

});