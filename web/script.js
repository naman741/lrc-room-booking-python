let roomsData = {};
let timeSlots = [];
let allBookings = [];
let selectedRoomType = "ALL";

// Switch tabs
function activateTab(tabName) {
  document.querySelectorAll(".tab-btn").forEach((b) => {
    b.classList.toggle("active", b.dataset.tab === tabName);
  });
  document.querySelectorAll(".tab-panel").forEach((p) => {
    p.classList.toggle("active", p.id === "tab-" + tabName);
  });
}

document.querySelectorAll(".tab-btn").forEach((btn) => {
  btn.addEventListener("click", () => activateTab(btn.dataset.tab));
});

if (window.location.hash === "#bookings") {
  activateTab("bookings");
}

// Quick date buttons (Dec 4 / Dec 5)
document.querySelectorAll("[data-quick-date]").forEach((btn) => {
  btn.addEventListener("click", () => {
    const chosen = btn.dataset.quickDate;
    document.getElementById("grid-date").value = chosen;
    document.getElementById("book_date").value = chosen;
    updateQuickDateButtons(chosen);
    document.getElementById("slot-inspector").classList.add("hidden");
    renderGrid();
  });
});

function updateQuickDateButtons(dateVal) {
  document.querySelectorAll("[data-quick-date]").forEach((b) => {
    b.classList.toggle("active", b.dataset.quickDate === dateVal);
  });
}

// Room type filter pills
document.querySelectorAll(".filter-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".filter-btn").forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    selectedRoomType = btn.dataset.roomType;
    renderGrid();
  });
});

async function loadData() {
  const res = await fetch("/api/data");
  const data = await res.json();
  roomsData = data.rooms;
  timeSlots = data.time_slots;
  allBookings = data.bookings;

  document.getElementById("sum-total").textContent = data.summary.total_bookings;
  document.getElementById("sum-students").textContent = data.summary.unique_students;
  document.getElementById("sum-peak").textContent = data.summary.peak_slot;

  fillDropdowns();
  renderRoomCards();
  renderGrid();
  renderBookingsTable();
}

function fillDropdowns() {
  const roomSelect = document.getElementById("room_id");
  const currentRoom = roomSelect.value;
  roomSelect.innerHTML = "";
  for (const [rid, info] of Object.entries(roomsData)) {
    const opt = document.createElement("option");
    opt.value = rid;
    opt.textContent = `${rid} - ${info.name} (${info.type}, Cap ${info.capacity})`;
    roomSelect.appendChild(opt);
  }
  if (currentRoom && roomsData[currentRoom]) roomSelect.value = currentRoom;
  updateRoomHint();

  const slotSelect = document.getElementById("slot");
  const currentSlot = slotSelect.value;
  slotSelect.innerHTML = "";
  timeSlots.forEach((slot) => {
    const opt = document.createElement("option");
    opt.value = slot;
    opt.textContent = slot;
    slotSelect.appendChild(opt);
  });
  if (currentSlot) slotSelect.value = currentSlot;
}

function updateRoomHint() {
  const rid = document.getElementById("room_id").value;
  const info = roomsData[rid];
  if (info) {
    document.getElementById("room-hint").textContent = `${info.type} • Max capacity: ${info.capacity} people`;
  }
}

document.getElementById("room_id").addEventListener("change", updateRoomHint);

function getTypeTagClass(type) {
  if (type === "GD Room") return "type-gd";
  if (type === "PhD Room") return "type-phd";
  return "type-lab";
}

function renderRoomCards() {
  const box = document.getElementById("room-pills");
  box.innerHTML = "";
  for (const [rid, info] of Object.entries(roomsData)) {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "room-chip";
    btn.innerHTML = `
      <div class="room-chip-top">
        <span>${rid}</span>
        <span class="type-tag ${getTypeTagClass(info.type)}">${info.type}</span>
      </div>
      <div class="room-chip-sub">${info.name} &bull; ${info.capacity} seats</div>
    `;
    btn.addEventListener("click", () => {
      document.getElementById("room_id").value = rid;
      updateRoomHint();
      flashFormCard();
    });
    box.appendChild(btn);
  }
}

function renderGrid() {
  const date = document.getElementById("grid-date").value;
  const roomIds = Object.keys(roomsData).filter((rid) => {
    return selectedRoomType === "ALL" || roomsData[rid].type === selectedRoomType;
  });

  const booked = {};
  allBookings.forEach((b) => {
    if (b.date === date) booked[`${b.room_id}|${b.slot}`] = b;
  });

  const thead = document.querySelector("#availability-grid thead");
  let headHtml = "<tr><th>Time Slot</th>";
  roomIds.forEach((rid) => {
    headHtml += `<th>${rid}<span class="th-sub">${roomsData[rid].capacity} seats</span></th>`;
  });
  thead.innerHTML = headHtml + "</tr>";

  const tbody = document.querySelector("#availability-grid tbody");
  tbody.innerHTML = "";
  timeSlots.forEach((slot) => {
    const tr = document.createElement("tr");
    let row = `<td>${slot}</td>`;
    roomIds.forEach((rid) => {
      const b = booked[`${rid}|${slot}`];
      if (b) {
        row += `<td><button type="button" class="slot-booked" onclick="inspectBooking('${b.booking_id}')">${b.booking_id}</button></td>`;
      } else {
        row += `<td><button type="button" class="slot-free" onclick="pickSlot('${rid}','${date}','${slot}')">Free</button></td>`;
      }
    });
    tr.innerHTML = row;
    tbody.appendChild(tr);
  });
}

function inspectBooking(bookingId) {
  const b = allBookings.find((item) => item.booking_id === bookingId);
  if (!b) return;
  const box = document.getElementById("slot-inspector");
  box.innerHTML = `
    <span><strong>${b.booking_id}</strong> (${b.room_id} &bull; ${b.slot}): Booked by <strong>${b.student_name}</strong> (${b.student_id}) &mdash; ${b.purpose} (Group of ${b.group_size})</span>
    <button type="button" class="inspector-close" onclick="document.getElementById('slot-inspector').classList.add('hidden')">&times;</button>
  `;
  box.classList.remove("hidden");
}

function flashFormCard() {
  const card = document.getElementById("booking-card");
  card.classList.add("highlight");
  setTimeout(() => card.classList.remove("highlight"), 700);
}

function pickSlot(roomId, date, slot) {
  document.getElementById("room_id").value = roomId;
  document.getElementById("book_date").value = date;
  document.getElementById("slot").value = slot;
  updateRoomHint();
  document.getElementById("recommendations-box").classList.add("hidden");
  flashFormCard();
  document.getElementById("student_id").focus();
}

function renderBookingsTable() {
  const q = document.getElementById("search-input").value.trim().toLowerCase();
  const tbody = document.querySelector("#bookings-table tbody");
  tbody.innerHTML = "";

  const list = allBookings.filter((b) => {
    if (!q) return true;
    return `${b.booking_id} ${b.room_id} ${b.date} ${b.slot} ${b.student_id} ${b.student_name} ${b.purpose}`.toLowerCase().includes(q);
  });

  if (list.length === 0) {
    tbody.innerHTML = '<tr><td colspan="9" style="text-align:center;color:#64748b;">No bookings found.</td></tr>';
    return;
  }

  list.forEach((b) => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td><strong>${b.booking_id}</strong></td>
      <td>${b.room_id}</td>
      <td>${b.date}</td>
      <td>${b.slot}</td>
      <td>${b.student_id}</td>
      <td>${b.student_name}</td>
      <td>${b.group_size}</td>
      <td>${b.purpose}</td>
      <td><button type="button" class="btn-danger" onclick="cancelBooking('${b.booking_id}')">Cancel</button></td>
    `;
    tbody.appendChild(tr);
  });
}

async function cancelBooking(bookingId) {
  if (!confirm(`Cancel booking ${bookingId}?`)) return;
  const res = await fetch("/api/cancel", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ booking_id: bookingId }),
  });
  const data = await res.json();
  if (data.status === "OK") {
    document.getElementById("slot-inspector").classList.add("hidden");
    await loadData();
  } else {
    alert(data.message);
  }
}

function showFeedback(type, msg) {
  const box = document.getElementById("booking-feedback");
  box.className = `feedback ${type}`;
  box.textContent = msg;
  box.classList.remove("hidden");
}

function showAlternatives(alts, freeSlots, requestedRoom) {
  const box = document.getElementById("recommendations-box");
  let html = "";

  if (!alts || alts.length === 0) {
    html += "<h4>Alternative Rooms</h4><p class='muted'>No other free rooms fit this group size at that time.</p>";
  } else {
    html += "<h4>Suggested Free Rooms (Best Fit)</h4>";
    alts.forEach((r) => {
      html += `
        <div class="rec-item">
          <span><strong>${r.room_id}</strong> - ${r.name} (Cap ${r.capacity}, Extra seats: ${r.extra_seats})</span>
          <button type="button" class="btn-pick" onclick="useAltRoom('${r.room_id}')">Book This</button>
        </div>
      `;
    });
  }

  if (freeSlots && freeSlots.length > 0 && requestedRoom) {
    html += `<div class="alt-slots-wrap"><span class="muted"><strong>Free slots in ${requestedRoom}:</strong></span><div class="alt-slot-chips">`;
    freeSlots.forEach((s) => {
      html += `<button type="button" class="alt-slot-btn" onclick="useAltSlot('${s}')">${s}</button>`;
    });
    html += "</div></div>";
  }

  box.innerHTML = html;
  box.classList.remove("hidden");
}

function useAltRoom(roomId) {
  document.getElementById("room_id").value = roomId;
  updateRoomHint();
  document.getElementById("booking-form").dispatchEvent(new Event("submit"));
}

function useAltSlot(slotVal) {
  document.getElementById("slot").value = slotVal;
  document.getElementById("booking-form").dispatchEvent(new Event("submit"));
}

document.getElementById("booking-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  document.getElementById("recommendations-box").classList.add("hidden");

  const payload = {
    room_id: document.getElementById("room_id").value,
    date: document.getElementById("book_date").value,
    slot: document.getElementById("slot").value,
    group_size: document.getElementById("group_size").value,
    student_id: document.getElementById("student_id").value,
    student_name: document.getElementById("student_name").value,
    purpose: document.getElementById("purpose").value,
  };

  const res = await fetch("/api/book", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await res.json();

  if (data.status === "OK") {
    showFeedback("ok", data.message);
    document.getElementById("grid-date").value = payload.date;
    updateQuickDateButtons(payload.date);
    await loadData();
  } else if (data.status === "ROOM_CLASH" || data.status === "CAPACITY_ERROR") {
    showFeedback("warn", data.message);
    showAlternatives(data.alternatives, data.free_slots, data.requested_room);
  } else {
    showFeedback("err", data.message);
  }
});

document.getElementById("grid-date").addEventListener("change", () => {
  const val = document.getElementById("grid-date").value;
  document.getElementById("book_date").value = val;
  updateQuickDateButtons(val);
  document.getElementById("slot-inspector").classList.add("hidden");
  renderGrid();
});

document.getElementById("search-input").addEventListener("input", renderBookingsTable);
document.getElementById("clear-search").addEventListener("click", () => {
  document.getElementById("search-input").value = "";
  renderBookingsTable();
});

loadData();
