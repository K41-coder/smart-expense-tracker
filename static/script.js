document.addEventListener("DOMContentLoaded", () => {
  const dateInput = document.querySelector('input[name="transaction_date"]');
  if (dateInput && !dateInput.value) {
    dateInput.value = new Date().toISOString().slice(0, 10);
  }
});
