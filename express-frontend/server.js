const express = require("express");
const axios = require("axios");
const path = require("path");
const os = require("os");

const app = express();
const PORT = process.env.PORT || 3000;
const BACKEND_URL = process.env.BACKEND_URL || "http://127.0.0.1:5000";

app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, "public")));

app.get("/health", (req, res) => {
  res.status(200).json({
    status: "healthy",
    service: "express-frontend",
    version: "1.2.0-cicd",
    hostname: os.hostname(),
    backend_url: BACKEND_URL
  });
});

app.post("/submit", async (req, res) => {
  try {
    const response = await axios.post(`${BACKEND_URL}/submit`, req.body, { timeout: 5000 });
    res.status(response.status).json(response.data);
  } catch (err) {
    res.status(502).json({
      error: "Failed to communicate with Flask backend",
      details: err.message
    });
  }
});

app.get("/api/submissions", async (req, res) => {
  try {
    const response = await axios.get(`${BACKEND_URL}/api/submissions`, { timeout: 5000 });
    res.status(200).json(response.data);
  } catch (err) {
    res.status(502).json({
      error: "Failed to fetch submissions",
      details: err.message
    });
  }
});

if (require.main === module) {
  app.listen(PORT, "0.0.0.0", () => {
    console.log(`Express Frontend listening on port ${PORT} -> Flask Backend: ${BACKEND_URL}`);
  });
}

module.exports = app;
