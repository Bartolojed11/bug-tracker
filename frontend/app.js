
const API = "http://localhost:8000";

async function loadBugs() {
  const res = await fetch(API + "/bugs");
  const data = await res.json();

  const list = document.getElementById("list");
  list.innerHTML = "";

  data.forEach(b => {
    const li = document.createElement("li");
    li.innerHTML = `${b.title} - ${b.status} - ${b.severity}
      <button onclick="deleteBug('${b.id}')">Delete</button>`;
    list.appendChild(li);
  });
}

async function createBug() {
  const title = document.getElementById("title").value;
  const desc = document.getElementById("desc").value;
  const severity = document.getElementById("severity").value;

  await fetch(API + "/bugs", {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({title, description: desc, severity})
  });

  loadBugs();
}

async function deleteBug(id) {
  await fetch(API + "/bugs/" + id, { method: "DELETE" });
  loadBugs();
}

loadBugs();
