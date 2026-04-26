let lastJoke = "";

async function getJoke() {
  const btn = document.getElementById("jkBtn");
  const ldr = document.getElementById("ldr");
  const msg = document.getElementById("msg");
  const jkBox = document.getElementById("jkBox");
  const typBadge = document.getElementById("typBadge");

  // Disable button & show loader
  btn.disabled = true;
  ldr.style.display = "block";
  msg.textContent = "";
  msg.className = "msg";

  try {
    const res = await fetch("/api/joke");

    if (!res.ok) {
      throw new Error("API se response nahin aay");
    }

    const dt = await res.json();

    if (dt.st === "ok") {
      lastJoke = dt.jk;
      document.getElementById("jkTxt").textContent = dt.jk;
      typBadge.textContent = `📌 ${dt.typ.toUpperCase()}`;

      msg.textContent = "✅ Mazedaar Joke Load!";
      msg.className = "msg succs";

      // Add animation
      jkBox.style.animation = "none";
      setTimeout(() => {
        jkBox.style.animation = "";
      }, 10);
    } else {
      throw new Error(dt.msg || "Kuch problem aay");
    }
  } catch (err) {
    msg.textContent = `❌ Oops! ${err.message}`;
    msg.className = "msg err";
    console.error("Err:", err);
  } finally {
    btn.disabled = false;
    ldr.style.display = "none";
  }
}

function copyJoke() {
  const cpBtn = document.getElementById("cpBtn");
  const msg = document.getElementById("msg");

  if (!lastJoke) {
    msg.textContent = "⚠️ Pehle Joke load karo!";
    msg.className = "msg err";
    return;
  }

  navigator.clipboard
    .writeText(lastJoke)
    .then(() => {
      msg.textContent = "✅ Joke copy ho gaya!";
      msg.className = "msg succs";
      cpBtn.style.transform = "scale(0.95)";
      setTimeout(() => {
        cpBtn.style.transform = "scale(1)";
      }, 200);
    })
    .catch(() => {
      msg.textContent = "❌ Copy nahin hua";
      msg.className = "msg err";
    });
}

// Load joke on page load
document.addEventListener("DOMContentLoaded", () => {
  getJoke();
});

// Allow Enter key to get new joke
document.addEventListener("keypress", (e) => {
  if (e.key === "Enter") {
    getJoke();
  }
});
