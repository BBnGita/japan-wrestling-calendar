const state = {
  events: [],
  month: new Date(new Date().getFullYear(), new Date().getMonth(), 1)
};

const $ = id => document.getElementById(id);

const weekdays = ["日", "月", "火", "水", "木", "金", "土"];

const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({
  "&": "&amp;",
  "<": "&lt;",
  ">": "&gt;",
  '"': "&quot;",
  "'": "&#39;"
}[c]));

function visibleEvents() {
  const promotion = $("promotionFilter").value;

  const prefectures = [
    ...$("prefectureFilter").selectedOptions
  ].map(option => option.value);

  return state.events.filter(e =>
    (!promotion || e.promotion === promotion) &&
    (
      prefectures.length === 0 ||
      prefectures.includes(e.prefecture)
    )
  );
}

function render() {
  const year = state.month.getFullYear();
  const month = state.month.getMonth();

  $("monthLabel").textContent =
    `${year}年${month + 1}月`;

  const events = visibleEvents();

  const first = new Date(year, month, 1);
  const start = new Date(year, month, 1 - first.getDay());

  const cal = $("calendar");
  cal.innerHTML = "";

  weekdays.forEach(d => {
    const el = document.createElement("div");
    el.className = "day-name";
    el.textContent = d;
    cal.append(el);
  });

  for (let i = 0; i < 42; i++) {
    const day = new Date(start);
    day.setDate(start.getDate() + i);

    const key =
      `${day.getFullYear()}-${String(day.getMonth()+1).padStart(2,"0")}-${String(day.getDate()).padStart(2,"0")}`;

    const cell = document.createElement("div");

    cell.className =
      "day-cell" +
      (day.getMonth() !== month ? " outside" : "");

    cell.innerHTML =
      `<span class="day-number">${day.getDate()}</span>`;

    events.filter(e => e.event_date === key).forEach(e => {
      const chip = document.createElement("span");
      chip.className = "event-chip";
      chip.textContent =
        `${e.promotion}: ${e.event_name || "大会名未発表"}`;
      cell.append(chip);
    });

    cal.append(cell);
  }

  const sorted = [...events].sort((a, b) =>
    a.event_date.localeCompare(b.event_date)
  );

  $("eventList").innerHTML = sorted.map(e => `
    <article class="event-card">
      <h3>${esc(e.event_date)} ${esc(e.event_name)}</h3>
      <p>${esc(e.promotion)}</p>
      <p>${esc(e.venue)} ${esc(e.prefecture)}</p>
      <p>開始 ${esc(e.start_time || "未発表")}</p>
      <a href="${esc(e.official_url)}"
         target="_blank"
         rel="noopener noreferrer">
        ${e.url_type === "schedule"
          ? "公式スケジュールを見る"
          : "大会詳細を見る"}
      </a>
    </article>
  `).join("") || "<p>該当する大会はありません。</p>";
}

async function init() {
  try {
    const response = await fetch("data/events.json");

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    state.events = await response.json();

    // 必須項目がそろった大会だけを表示
    state.events = state.events.filter(e =>
      e.promotion &&
      e.event_date &&
      e.official_url
    );

    const promotions = [
      ...new Set(state.events.map(e => e.promotion).filter(Boolean))
    ].sort();

    const prefectures = [
      ...new Set(state.events.map(e => e.prefecture).filter(Boolean))
    ].sort();

    promotions.forEach(v =>
      $("promotionFilter").add(new Option(v, v))
    );

    prefectures.forEach(v =>
      $("prefectureFilter").add(new Option(v, v))
    );

  } catch (e) {
    $("eventList").textContent =
      "大会データを読み込めませんでした。";
  }

  $("prevMonth").onclick = () => {
    state.month.setMonth(state.month.getMonth() - 1);
    render();
  };

  $("nextMonth").onclick = () => {
    state.month.setMonth(state.month.getMonth() + 1);
    render();
  };

  $("promotionFilter").onchange = render;
  $("prefectureFilter").onchange = render;

  render();
}

init();
