// Global variables
let chatHistory = [];
let isLoading = false;

// Initialize
document.addEventListener("DOMContentLoaded", function () {
  loadMenuData();
  document.getElementById("messageInput").focus();
});

// Send message function
function sendMessage(event) {
  event.preventDefault();

  const input = document.getElementById("messageInput");
  const message = input.value.trim();

  if (!message) return;
  if (isLoading) return;

  // Add user message to UI
  addMessage(message, "user");
  input.value = "";
  input.focus();

  // Show typing indicator
  isLoading = true;

  // Send to backend
  fetch("/api/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ message: message }),
  })
    .then((response) => response.json())
    .then((data) => {
      isLoading = false;
      if (data.success) {
        addMessage(data.response, "bot");
      } else {
        addMessage("Sorry, something went wrong. Please try again.", "bot");
      }
    })
    .catch((error) => {
      isLoading = false;
      console.error("Error:", error);
      addMessage(
        "Error connecting to server. Please check your connection.",
        "bot",
      );
    });
}

// Add message to chat
function addMessage(text, type) {
  const chatMessages = document.getElementById("chatMessages");
  const messageDiv = document.createElement("div");
  messageDiv.className = `message ${type}-message`;

  const contentDiv = document.createElement("div");
  contentDiv.className = "message-content";
  contentDiv.innerHTML = text.replace(/\n/g, "<br>");

  const timeSpan = document.createElement("span");
  timeSpan.className = "message-time";
  timeSpan.textContent = new Date().toLocaleTimeString("en-US", {
    hour: "2-digit",
    minute: "2-digit",
    hour12: true,
  });

  messageDiv.appendChild(contentDiv);
  messageDiv.appendChild(timeSpan);
  chatMessages.appendChild(messageDiv);

  // Scroll to bottom
  chatMessages.scrollTop = chatMessages.scrollHeight;

  // Store in history
  chatHistory.push({ text, type, time: timeSpan.textContent });
}

// Quick action handler
function quickAction(action) {
  const actions = {
    menu: "Show me the menu",
    reservation: "I want to make a reservation",
    order: "How do I track my order?",
    help: "Help",
  };

  if (actions[action]) {
    const input = document.getElementById("messageInput");
    input.value = actions[action];
    sendMessage(new Event("submit"));
  }
}

// Suggest action when clicking suggestion
function suggestAction(action) {
  const input = document.getElementById("messageInput");
  input.value = action;
  input.focus();
}

// Clear chat
function clearChat() {
  if (confirm("Are you sure you want to clear the chat history?")) {
    document.getElementById("chatMessages").innerHTML = "";
    chatHistory = [];

    // Reload initial message
    setTimeout(() => {
      addMessage(
        "👋 Assalam-o-Alaikum! Welcome to Taste Palace Restaurant.\n\nI'm here to help you with menus, reservations, and order tracking.\n\nType 'menu' to see our dishes, or click 'Help' to learn more!",
        "bot",
      );
    }, 100);
  }
}

// Load and display menu
function loadMenuData() {
  fetch("/api/menu")
    .then((response) => response.json())
    .then((data) => {
      displayMenu(data);
    })
    .catch((error) => console.error("Error loading menu:", error));
}

function displayMenu(menuData) {
  const menuContent = document.getElementById("menuContent");
  menuContent.innerHTML = "";

  for (const [category, items] of Object.entries(menuData)) {
    const categoryDiv = document.createElement("div");
    categoryDiv.style.gridColumn = "1 / -1";

    const categoryTitle = document.createElement("h3");
    categoryTitle.textContent = category.toUpperCase();
    categoryTitle.style.marginTop = "20px";
    categoryTitle.style.marginBottom = "15px";
    categoryTitle.style.color = "#D32F2F";
    categoryTitle.style.borderBottom = "2px solid #D32F2F";
    categoryTitle.style.paddingBottom = "10px";

    categoryDiv.appendChild(categoryTitle);
    menuContent.appendChild(categoryDiv);

    items.forEach((item) => {
      const itemDiv = document.createElement("div");
      itemDiv.className = "menu-item";
      itemDiv.innerHTML = `
                <div class="menu-item-name">${item.name}</div>
                <div class="menu-item-desc">${item.desc}</div>
                <div class="menu-item-price">Rs. ${item.price}</div>
            `;
      menuContent.appendChild(itemDiv);
    });
  }
}

// Modal functions
function openModal(modalId) {
  const modal = document.getElementById(modalId);
  modal.classList.add("show");
}

function closeModal(modalId) {
  const modal = document.getElementById(modalId);
  modal.classList.remove("show");
}

function submitReservation(event) {
  event.preventDefault();

  const form = event.target;
  const formData = new FormData(form);
  const message = `Book for ${formData.get("name")} on ${formData.get("date")} at ${formData.get("time")} for ${formData.get("guests")} guests`;

  const input = document.getElementById("messageInput");
  input.value = message;
  sendMessage(new Event("submit"));

  closeModal("resModal");
  form.reset();
}

// Close modal when clicking outside
window.onclick = function (event) {
  const menuModal = document.getElementById("menuModal");
  const resModal = document.getElementById("resModal");

  if (event.target === menuModal) {
    closeModal("menuModal");
  }
  if (event.target === resModal) {
    closeModal("resModal");
  }
};

// Enter key to send message
document.addEventListener("DOMContentLoaded", function () {
  const input = document.getElementById("messageInput");
  input.addEventListener("keypress", function (e) {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage(new Event("submit"));
    }
  });
});
