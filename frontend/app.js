const express = require("express")

const app = express()

const port = 3000;

const sanitizeHtml = require("sanitize-html");

app.set("view engine", "ejs");
app.use(express.static("public"));
app.use(express.urlencoded({ extended: true }));

app.listen(port, ()=>{
    console.log(`Server running at http://localhost:${port}`);
})

app.get('/',(req, res)=>{
    res.render("index.ejs");
})

app.post("/research", async (req, res) => {
    const topic = req.body.topic;

    try {
        const response = await fetch("http://127.0.0.1:8000/research", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ topic })
        });

        const result = await response.json();

        const { marked } = await import("marked");

        const formatMarkdown = (content) => {
            const html = marked.parse(content || "No content available.");
            return sanitizeHtml(html);
        };

        res.render("result", {
            topic,
            report: formatMarkdown(result.report),
            feedback: formatMarkdown(result.feedback),
            searchResults: formatMarkdown(result.search_results),
            readerResults: formatMarkdown(result.reader_results)
        });

    } catch (error) {
        console.log(error);
        res.status(500).send("Python backend connection failed");
    }
});