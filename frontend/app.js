async function ingest() {
  const repoPath = document.getElementById("repoPath").value.trim();
  const status = document.getElementById("ingestStatus");

  if (!repoPath) {
    status.innerText = "Please enter a repository path.";
    return;
  }

  status.innerText = "Indexing repository...";

  try {
    const res = await fetch("http://127.0.0.1:8000/ingest", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ path: repoPath })
    });

    const data = await res.json();
    status.innerText = data.status || "Repository indexed.";
  } catch (err) {
    status.innerText = "Failed to index repository.";
  }
}

async function ask() {
  const question = document.getElementById("question").value.trim();
  const mode = document.getElementById("mode").value;
  const output = document.getElementById("output");
  const status = document.getElementById("queryStatus");

  if (!question) {
    status.innerText = "Please enter a question.";
    return;
  }

  status.innerText = "Thinking...";
  output.innerText = "";

  try {
    const res = await fetch("http://127.0.0.1:8000/explain", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, mode })
    });

    const data = await res.json();
    output.innerText = data.answer;
    status.innerText = "Done.";
  } catch (err) {
    status.innerText = "Error connecting to backend.";
  }
}
