const BACKEND_URL = "http://127.0.0.1:8000";

// Booking
document.getElementById("bookBtn").addEventListener("click", async () => {
    const seatNumber = document.getElementById("bookSeatNumber").value;
    const customerName = document.getElementById("bookCustomerName").value.trim();
    const msg = document.getElementById("bookMsg");

    if (!seatNumber || !customerName) {
        msg.textContent = "Please enter both a seat number and a name.";
        return;
    }

    try {
        const response = await fetch(`${BACKEND_URL}/book`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                seat_number: parseInt(seatNumber),
                customer_name: customerName
            })
        });
        const data = await response.json();
        msg.textContent = data.message;
        refreshAllPanels();
    } catch (error) {
        msg.textContent = "Something went wrong. Is the backend running?";
        console.error(error);
    }
});

// Cancel
document.getElementById("cancelBtn").addEventListener("click", async () => {
    const seatNumber = document.getElementById("cancelSeatNumber").value;
    const msg = document.getElementById("cancelMsg");

    if (!seatNumber) {
        msg.textContent = "Please enter a seat number.";
        return;
    }

    try {
        const response = await fetch(`${BACKEND_URL}/cancel/${seatNumber}`, { method: "POST" });
        const data = await response.json();
        msg.textContent = data.message;
        refreshAllPanels();
    } catch (error) {
        msg.textContent = "Something went wrong. Is the backend running?";
        console.error(error);
    }
});

// Reallocate
document.getElementById("reallocateBtn").addEventListener("click", async () => {
    const msg = document.getElementById("reallocateMsg");

    try {
        const response = await fetch(`${BACKEND_URL}/reallocate`, { method: "POST" });
        const data = await response.json();
        msg.textContent = data.message;
        refreshAllPanels();
    } catch (error) {
        msg.textContent = "Something went wrong. Is the backend running?";
        console.error(error);
    }
});

// Search
document.getElementById("searchBtn").addEventListener("click", async () => {
    const seatNumber = document.getElementById("searchSeatNumber").value;
    const msg = document.getElementById("searchMsg");

    if (!seatNumber) {
        msg.textContent = "Please enter a seat number.";
        return;
    }

    try {
        const response = await fetch(`${BACKEND_URL}/search/${seatNumber}`);
        const data = await response.json();
        msg.textContent = data.found
            ? `Found: Seat ${seatNumber} belongs to ${data.customer_name}`
            : `No ticket found for seat ${seatNumber}.`;
    } catch (error) {
        msg.textContent = "Something went wrong. Is the backend running?";
        console.error(error);
    }
});

// --- Live panels ---
async function refreshAllPanels() {
    await refreshSeats();
    await refreshWaitingList();
    await refreshCancellations();
}

async function refreshSeats() {
    const response = await fetch(`${BACKEND_URL}/seats`);
    const data = await response.json();
    const list = document.getElementById("seatsList");
    list.innerHTML = data.seats.length === 0
        ? "<li class='text-slate-500'>No seats allocated.</li>"
        : data.seats.map(s => `<li class="seat-item">Seat ${s[0]}: ${s[1]}</li>`).join("");
}

async function refreshWaitingList() {
    const response = await fetch(`${BACKEND_URL}/waiting-list`);
    const data = await response.json();
    const list = document.getElementById("waitingList");
    list.innerHTML = data.waiting_list.length === 0
        ? "<li class='text-slate-500'>No one waiting.</li>"
        : data.waiting_list.map((name, i) => `<li class="seat-item waiting-item">${i + 1}. ${name}</li>`).join("");
}

async function refreshCancellations() {
    const response = await fetch(`${BACKEND_URL}/cancellations`);
    const data = await response.json();
    const list = document.getElementById("cancellationsList");
    list.innerHTML = data.cancellations.length === 0
        ? "<li class='text-slate-500'>No cancellations.</li>"
        : data.cancellations.map(s => `<li class="seat-item cancel-item">Seat ${s}</li>`).join("");
}

// Load current state when the page first opens
refreshAllPanels();