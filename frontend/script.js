
const canvas = document.getElementById("particleCanvas");
const ctx = canvas.getContext("2d");
const image = document.getElementById("portraitSource");

let particles = [];
let width = 0;
let height = 0;
let animationFrame = null;

const PARTICLE_COUNT = 20000;
const SAMPLE_WIDTH = 1500;
const SAMPLE_STEP = 5;

const mouse = {
    x: -1000,
    y: -1000,
    radius: 110
};

function resizeCanvas() {
    const rect = canvas.getBoundingClientRect();

    if (!rect.width || !rect.height) return;

    const dpr = Math.min(window.devicePixelRatio || 1, 1.5);

    width = rect.width;
    height = rect.height;

    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);

    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    createParticles();
}

function createParticles() {
    if (!image.complete || !image.naturalWidth) return;

    const offCanvas = document.createElement("canvas");
    const offCtx = offCanvas.getContext("2d", {
        willReadFrequently: true
    });

    const sampleHeight = Math.round(
        SAMPLE_WIDTH * image.naturalHeight / image.naturalWidth
    );

    offCanvas.width = SAMPLE_WIDTH;
    offCanvas.height = sampleHeight;

    offCtx.drawImage(
        image,
        0,
        0,
        SAMPLE_WIDTH,
        sampleHeight
    );

    const imageData = offCtx.getImageData(
        0,
        0,
        SAMPLE_WIDTH,
        sampleHeight
    );

    const data = imageData.data;
    const selected = [];

    // Detect blue and cyan particles instead of average brightness.
    for (let y = 0; y < sampleHeight; y += SAMPLE_STEP) {
        for (let x = 0; x < SAMPLE_WIDTH; x += SAMPLE_STEP) {

            const i = (y * SAMPLE_WIDTH + x) * 4;

            const r = data[i];
            const g = data[i + 1];
            const b = data[i + 2];
            const a = data[i + 3];

            const isBlueParticle =
                b > 45 &&
                b > r * 1.25 &&
                g > r * 1.15;

            if (isBlueParticle && a > 100) {
                selected.push({
                    x,
                    y,
                    r,
                    g,
                    b
                });
            }
        }
    }

    if (!selected.length) {
        console.error("No cyan particles detected.");
        return;
    }

    // Find silhouette boundaries.
    let minX = SAMPLE_WIDTH;
    let maxX = 0;
    let minY = sampleHeight;
    let maxY = 0;

    for (const p of selected) {
        minX = Math.min(minX, p.x);
        maxX = Math.max(maxX, p.x);
        minY = Math.min(minY, p.y);
        maxY = Math.max(maxY, p.y);
    }

    const subjectWidth = maxX - minX;
    const subjectHeight = maxY - minY;

    const padding = 12;

    const scale = Math.min(
        (width - padding * 2) / subjectWidth,
        (height - padding * 2) / subjectHeight
    ) * 0.75;

    // Align the silhouette towards the right.
    const renderedWidth = subjectWidth * scale;
    const renderedHeight = subjectHeight * scale;

    const offsetX = Math.max(
        padding,
        width - renderedWidth - padding - 400
    );

    const offsetY = (height - renderedHeight) / 2;

    const count = Math.min(
        PARTICLE_COUNT,
        selected.length
    );

    particles = [];

    // Distribute particles evenly across the silhouette.
    for (let i = 0; i < count; i++) {

        const index = Math.floor(
            i * selected.length / count
        );

        const p = selected[index];

        const targetX =
            offsetX + (p.x - minX) * scale;

        const targetY =
            offsetY + (p.y - minY) * scale;

        particles.push({
            x: targetX,
            y: targetY,

            targetX,
            targetY,

            vx: 0,
            vy: 0,

            size: 0.8 + Math.random() * 0.55,

            color: `rgb(${p.r}, ${p.g}, ${p.b})`
        });
    }

    console.log("DECYPHER particles:", particles.length);
}

function drawParticles() {

    ctx.clearRect(0, 0, width, height);

    for (const p of particles) {

        const dx = p.x - mouse.x;
        const dy = p.y - mouse.y;

        const distanceSquared = dx * dx + dy * dy;

        // Mouse interaction.
        if (
            distanceSquared < mouse.radius * mouse.radius &&
            distanceSquared > 0
        ) {

            const distance = Math.sqrt(distanceSquared);

            const force =
                (mouse.radius - distance) / mouse.radius;

            const angle = Math.atan2(dy, dx);

            p.vx += Math.cos(angle) * force * 2.2;
            p.vy += Math.sin(angle) * force * 2.2;
        }

        // Return particles to their original positions.
        p.vx += (p.targetX - p.x) * 0.045;
        p.vy += (p.targetY - p.y) * 0.045;

        p.vx *= 0.86;
        p.vy *= 0.86;

        p.x += p.vx;
        p.y += p.vy;

        ctx.fillStyle = p.color;

        ctx.beginPath();

        ctx.arc(
            p.x,
            p.y,
            p.size,
            0,
            Math.PI * 2
        );

        ctx.fill();
    }

    animationFrame = requestAnimationFrame(drawParticles);
}

canvas.addEventListener("mousemove", event => {

    const rect = canvas.getBoundingClientRect();

    mouse.x = event.clientX - rect.left;
    mouse.y = event.clientY - rect.top;
});

canvas.addEventListener("mouseleave", () => {
    mouse.x = -1000;
    mouse.y = -1000;
});

canvas.addEventListener("touchmove", event => {

    const rect = canvas.getBoundingClientRect();
    const touch = event.touches[0];

    mouse.x = touch.clientX - rect.left;
    mouse.y = touch.clientY - rect.top;

}, { passive: true });

canvas.addEventListener("touchend", () => {
    mouse.x = -1000;
    mouse.y = -1000;
});

window.addEventListener("resize", resizeCanvas);

function startAnimation() {

    if (animationFrame) {
        cancelAnimationFrame(animationFrame);
    }

    resizeCanvas();

    if (particles.length) {
        drawParticles();
    }
}

if (image.complete && image.naturalWidth > 0) {

    startAnimation();

} else {

    image.addEventListener("load", startAnimation, {
        once: true
    });

    image.addEventListener("error", () => {
        console.error(
            "Image loading failed. Check assets/silhouette.jpeg"
        );
    }, { once: true });
}
