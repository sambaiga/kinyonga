// Copies an install command: a button with data-copy puts its text on the clipboard and shows a tick for a moment.
document.querySelectorAll("[data-copy]").forEach((button) =>
  button.addEventListener("click", () => {
    navigator.clipboard.writeText(button.dataset.copy).then(() => {
      const icon = button.querySelector("i");
      icon.className = "bi bi-clipboard-check";
      setTimeout(() => { icon.className = "bi bi-clipboard"; }, 1500);
    });
  }),
);

// Filters a listing by type chip, topic and search text, and hides a year with nothing left to show.
// Markup: [data-list] holds [data-group] (a year) with [data-item] (data-type, data-topic) inside;
// [data-chip] links, one select[data-topic-select], one input[data-search], [data-status], [data-empty].
(() => {
  const list = document.querySelector("[data-list]");
  if (!list) return;
  const items = [...list.querySelectorAll("[data-item]")];
  const groups = [...list.querySelectorAll("[data-group]")];
  const chips = [...document.querySelectorAll("[data-chip]")];
  const topic = document.querySelector("[data-topic-select]");
  const search = document.querySelector("[data-search]");
  const status = document.querySelector("[data-status]");
  const empty = document.querySelector("[data-empty]");
  let type = "all";

  const apply = () => {
    const text = search ? search.value.trim().toLowerCase() : "";
    const wanted = topic ? topic.value : "all";
    let shown = 0;
    items.forEach((item) => {
      const match =
        (type === "all" || item.dataset.type === type) &&
        (wanted === "all" || item.dataset.topic === wanted) &&
        (!text || item.textContent.toLowerCase().includes(text));
      item.hidden = !match;
      if (match) shown += 1;
    });
    groups.forEach((group) => {
      const visible = group.querySelectorAll("[data-item]:not([hidden])").length;
      group.hidden = visible === 0;
      const count = group.querySelector("[data-count]");
      if (count) count.textContent = visible;
    });
    if (status) status.textContent = shown + " of " + items.length + " shown";
    if (empty) empty.hidden = shown !== 0;
  };

  chips.forEach((chip) =>
    chip.addEventListener("click", (event) => {
      event.preventDefault();
      type = chip.dataset.chip;
      chips.forEach((other) => {
        const on = other === chip;
        other.classList.toggle("active", on);
        other.setAttribute("aria-pressed", on);
      });
      apply();
    }),
  );
  if (topic) topic.addEventListener("change", apply);
  if (search) search.addEventListener("input", apply);
  apply();
})();
