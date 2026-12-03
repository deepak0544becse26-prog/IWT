# 26CSE0106 — Introduction to Web Technologies (IWT)

Complete implementation of all 24 Lab Plan practicals (CO1–CO6) for **B.E. Computer Science & Engineering**, Chitkara University Institute of Engineering and Technology (Session 2026–2027, Batch 1st/2026).

- **Author / GitHub:** `deepak0544becse26-prog` (`deepak0544.becse26@chitkara.edu.in`)
- **Live Portal Entrypoint:** [`index.html`](./index.html)

## Lab Plan Index

| Lab No. | Practical Topic | CO | Folder |
| :--- | :--- | :--- | :--- |
| 1–2 | Client-Server Architecture &amp; HTTP Observation | CO1 | [`lab-01-02-client-server-http`](./lab-01-02-client-server-http/) |
| 3–4 | Personal Profile (HTML5 Document, Headings, Formatting, Links) | CO2 | [`lab-03-04-personal-profile`](./lab-03-04-personal-profile/) |
| 5–6 | Department Webpage with Semantic HTML5 Elements | CO2 | [`lab-05-06-semantic-department`](./lab-05-06-semantic-department/) |
| 7–8 | Course Info Webpage (Ordered/Unordered/Nested Lists, Tables, Links) | CO2 | [`lab-07-08-course-information`](./lab-07-08-course-information/) |
| 9–10 | College Event Webpage (Images, Audio, Video + Captions) | CO2 | [`lab-09-10-college-event-media`](./lab-09-10-college-event-media/) |
| 11–12 | Online Student Registration Form | CO2 | [`lab-11-12-student-registration-form`](./lab-11-12-student-registration-form/) |
| 13–14 | HTML5 Form Validation (`required`, `pattern`, `min`, `max`, etc.) | CO2 | [`lab-13-14-form-validation`](./lab-13-14-form-validation/) |
| 15–16 | Course Webpage with Meta Tags, Favicon &amp; Basic SEO | CO2 | [`lab-15-16-seo-meta-course`](./lab-15-16-seo-meta-course/) |
| 17–18 | Student Portal Applying UI/UX Principles | CO3 | [`lab-17-18-student-portal-uiux`](./lab-17-18-student-portal-uiux/) |
| 19–20 | Accessible Student Portal (Semantic Landmarks, Labels, Keyboard Nav) | CO3 | [`lab-19-20-accessible-portal`](./lab-19-20-accessible-portal/) |
| 21–22 | Inline, Internal &amp; External CSS, Colors, Units &amp; Typography | CO4 | [`lab-21-22-css-intro`](./lab-21-22-css-intro/) |
| 23–24 | Student Profile: CSS Selectors, Specificity &amp; Inheritance | CO4 | [`lab-23-24-css-selectors-specificity`](./lab-23-24-css-selectors-specificity/) |
| 25–26 | Product/Service Cards: CSS Box Model &amp; `box-sizing` | CO4 | [`lab-25-26-box-model-cards`](./lab-25-26-box-model-cards/) |
| 27–28 | Responsive Food Menu Catalogue with CSS Flexbox | CO4 | [`lab-27-28-flexbox-catalogue`](./lab-27-28-flexbox-catalogue/) |
| 29–30 | Responsive News Portal (Viewport/Relative Units &amp; Media Queries) | CO4 | [`lab-29-30-responsive-news-portal`](./lab-29-30-responsive-news-portal/) |
| 31–32 | Pseudo-Classes &amp; Pseudo-Elements (`::before`, `::after`) | CO4 | [`lab-31-32-pseudo-classes-elements`](./lab-31-32-pseudo-classes-elements/) |
| 33–34 | CSS Transforms, Transitions &amp; Keyframe Animations | CO4 | [`lab-33-34-transforms-animations`](./lab-33-34-transforms-animations/) |
| 35–36 | Bootstrap 5.3 Grid System &amp; Utility Classes | CO5 | [`lab-35-36-bootstrap-grid`](./lab-35-36-bootstrap-grid/) |
| 37–38 | Bootstrap 5.3 Student Portal Interface | CO5 | [`lab-37-38-bootstrap-student-portal`](./lab-37-38-bootstrap-student-portal/) |
| 39–40 | Website Debugging &amp; HTML/CSS Validation | CO6 | [`lab-39-40-debugging-validation`](./lab-39-40-debugging-validation/) |
| 41–44 | Cross-Browser Testing &amp; Performance Optimization | CO6 | [`lab-41-44-performance-optimization`](./lab-41-44-performance-optimization/) |
| 45–48 | Static Website Deployment on GitHub Pages | CO6 | [`lab-45-48-github-pages-deployment`](./lab-45-48-github-pages-deployment/) |
| 49–52 | Website Maintenance, Link Verification &amp; Audit | CO6 | [`lab-49-52-website-maintenance`](./lab-49-52-website-maintenance/) |
| 53–60 | Capstone Mini Project: CUIET TechSphere 2026 | CO1–CO6 | [`lab-53-60-mini-project`](./lab-53-60-mini-project/) |

## Local Preview &amp; Verification

```sh
# 1. Run link, HTML5 structure, and accessibility verification
python3 scripts/verify_repo.py

# 2. Serve locally over HTTP (required for Lab 1-2 fetch() DevTools inspection)
python3 -m http.server 8080
```
