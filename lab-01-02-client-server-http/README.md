# Lab 1-2: Client-Server Architecture & HTTP Observation

**Course Outcome:** CO1  
**Objective:** Explain Client-Server Architecture and observe HTTP Requests and Responses using Browser Developer Tools.

## Steps to Observe in Browser Developer Tools
1. Serve the repository over HTTP (e.g., `python3 -m http.server 8080` from repo root).
2. Open `http://localhost:8080/lab-01-02-client-server-http/index.html`.
3. Press `F12` (or `Cmd + Option + I` on macOS) and open the **Network** tab.
4. Click **Send GET (200 OK)** and **Send GET (404 Not Found)** to observe:
   - Request URL, Request Method (`GET`), Status Code (`200` / `404`), Request Headers, Response Headers, and Response Body.
