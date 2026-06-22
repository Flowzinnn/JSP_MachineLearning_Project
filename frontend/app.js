const API_BASE = `${window.location.origin}/api/v1`;

const FIELD_OPTIONS = {
  job_title: [
    "AI Engineer",
    "Backend Developer",
    "Business Analyst",
    "Cloud Engineer",
    "Cybersecurity Analyst",
    "Data Analyst",
    "Data Scientist",
    "DevOps Engineer",
    "Frontend Developer",
    "Machine Learning Engineer",
    "Product Manager",
    "Software Engineer",
  ],
  education_level: ["High School", "Diploma", "Bachelor", "Master", "PhD"],
  industry: [
    "Consulting",
    "Education",
    "Finance",
    "Government",
    "Healthcare",
    "Manufacturing",
    "Media",
    "Retail",
    "Technology",
    "Telecom",
  ],
  company_size: ["Startup", "Small", "Medium", "Large", "Enterprise"],
  location: [
    "Australia",
    "Canada",
    "Germany",
    "India",
    "Netherlands",
    "Remote",
    "Singapore",
    "Sweden",
    "UK",
    "USA",
  ],
  remote_work: ["No", "Hybrid", "Yes"],
};

const NUMERIC_FIELDS = new Set(["experience_years", "skills_count", "certifications"]);

function populateSelectFields() {
  for (const [fieldName, options] of Object.entries(FIELD_OPTIONS)) {
    const select = document.getElementById(fieldName);
    select.innerHTML = options
      .map((option) => `<option value="${option}">${option}</option>`)
      .join("");
  }
}

function buildPayload(form) {
  const formData = new FormData(form);
  const payload = {};

  for (const [key, value] of formData.entries()) {
    payload[key] = NUMERIC_FIELDS.has(key) ? Number(value) : value;
  }

  return payload;
}

function formatCurrency(amount, currency) {
  return new Intl.NumberFormat("pt-BR", {
    style: "currency",
    currency: currency || "BRL",
  }).format(amount);
}

async function extractErrorMessage(response) {
  try {
    const body = await response.json();

    if (Array.isArray(body.detail)) {
      return body.detail.map((item) => item.msg).join(" | ");
    }

    if (typeof body.detail === "string") {
      return body.detail;
    }
  } catch (_error) {
    // resposta sem corpo JSON, segue para a mensagem genérica
  }

  return `A API respondeu com erro (status ${response.status}).`;
}

function showError(message) {
  const errorBox = document.getElementById("form-error");
  errorBox.textContent = message;
  errorBox.hidden = false;
}

function hideError() {
  document.getElementById("form-error").hidden = true;
}

function showResult(data) {
  const resultCard = document.getElementById("result-card");
  document.getElementById("result-value").textContent = formatCurrency(
    data.estimated_salary,
    data.currency
  );
  document.getElementById("result-model").textContent = `Modelo: ${data.model_name}`;
  resultCard.hidden = false;
}

function hideResult() {
  document.getElementById("result-card").hidden = true;
}

async function handleSubmit(event) {
  event.preventDefault();
  hideError();
  hideResult();

  const form = event.target;
  const submitButton = document.getElementById("submit-button");
  const payload = buildPayload(form);

  submitButton.disabled = true;
  submitButton.textContent = "Calculando...";

  try {
    const response = await fetch(`${API_BASE}/predictions/salary`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });

    if (!response.ok) {
      showError(await extractErrorMessage(response));
      return;
    }

    showResult(await response.json());
  } catch (_networkError) {
    showError("Não foi possível conectar à API. Verifique se o servidor está rodando.");
  } finally {
    submitButton.disabled = false;
    submitButton.textContent = "Estimar salário";
  }
}

populateSelectFields();
document.getElementById("prediction-form").addEventListener("submit", handleSubmit);
