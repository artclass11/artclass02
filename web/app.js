const form = document.querySelector("#offer-form");
const mode = document.querySelector("#pricing-mode");
const fixedPriceField = document.querySelector("#fixed-price-field");
const estimateFields = document.querySelector("#estimate-fields");
const replacementToggle = form.elements.temporary_replacement_available;
const replacementCostField = document.querySelector("#replacement-cost-field");
const serviceList = document.querySelector("#service-list");
const message = document.querySelector("#form-message");
const preview = document.querySelector("#preview-content");
const placeholder = document.querySelector("#preview-placeholder");
const printButton = document.querySelector("#print-button");

function updatePricingFields() {
  const isEstimate = mode.value === "estimate";
  fixedPriceField.hidden = isEstimate;
  estimateFields.hidden = !isEstimate;
  form.elements.fixed_price.required = !isEstimate;
  form.elements.price_calculation_method.required = isEstimate;
  form.elements.maximum_price.required = isEstimate;
}

function updateReplacementFields() {
  replacementCostField.hidden = !replacementToggle.checked;
  form.elements.temporary_replacement_cost.required = replacementToggle.checked;
}

function addServiceRow() {
  const row = document.createElement("div");
  row.className = "service-row";

  const name = document.createElement("input");
  name.type = "text";
  name.maxLength = 120;
  name.placeholder = "Service (e.g. delivery)";
  name.setAttribute("aria-label", "Optional service name");

  const cost = document.createElement("input");
  cost.type = "number";
  cost.min = "0";
  cost.step = "0.01";
  cost.placeholder = "Cost";
  cost.setAttribute("aria-label", "Optional service cost");

  const remove = document.createElement("button");
  remove.type = "button";
  remove.textContent = "×";
  remove.setAttribute("aria-label", "Remove optional service");
  remove.addEventListener("click", () => row.remove());

  row.append(name, cost, remove);
  serviceList.append(row);
}

function readOffer() {
  const values = new FormData(form);
  const offer = {
    repairer: {
      identity: values.get("identity"),
      address: values.get("address"),
      telephone: values.get("telephone"),
      email: values.get("email"),
      online_contact: values.get("online_contact") || null,
    },
    good: values.get("good"),
    nature_of_defect: values.get("nature_of_defect"),
    suggested_repair: values.get("suggested_repair"),
    currency: values.get("currency"),
    time_to_complete_days: Number(values.get("time_to_complete_days")),
    temporary_replacement_available: replacementToggle.checked,
    temporary_replacement_cost: replacementToggle.checked
      ? values.get("temporary_replacement_cost")
      : null,
    handover_place: values.get("handover_place"),
    ancillary_services: [...serviceList.querySelectorAll(".service-row")]
      .map((row) => ({
        name: row.querySelector('input[type="text"]').value.trim(),
        cost: row.querySelector('input[type="number"]').value,
      }))
      .filter((service) => service.name || service.cost),
    validity_days: Number(values.get("validity_days")),
    additional_information: values.get("additional_information") || null,
  };

  if (mode.value === "fixed") {
    offer.fixed_price = values.get("fixed_price");
  } else {
    offer.price_calculation_method = values.get("price_calculation_method");
    offer.maximum_price = values.get("maximum_price");
  }
  offer.ancillary_services = offer.ancillary_services.map((service) => ({
    ...service,
    cost: service.cost,
  }));
  return offer;
}

function setField(name, value) {
  const target = preview.querySelector(`[data-field="${name}"]`);
  target.textContent = value || "—";
}

function money(amount, currency) {
  return `${currency} ${amount}`;
}

function renderPreview(documentData) {
  const offer = documentData.offer;
  setField("issued_on", `Issued ${documentData.issued_on}`);
  setField("repairer-identity", offer.repairer.identity);
  const contact = [
    offer.repairer.address,
    offer.repairer.telephone,
    offer.repairer.email,
    offer.repairer.online_contact,
  ].filter(Boolean).join(" · ");
  setField("repairer-contact", contact);
  setField("good", offer.good);
  setField("defect", offer.nature_of_defect);
  setField("repair", offer.suggested_repair);
  setField(
    "price",
    offer.fixed_price !== null
      ? money(offer.fixed_price, offer.currency)
      : `${offer.price_calculation_method} · maximum ${money(offer.maximum_price, offer.currency)}`,
  );
  setField("time", `${offer.time_to_complete_days} day(s)`);
  setField(
    "replacement",
    offer.temporary_replacement_available
      ? `Available · ${money(offer.temporary_replacement_cost, offer.currency)}`
      : "Not available",
  );
  setField("handover", offer.handover_place);
  setField("valid_until", documentData.valid_until);

  const serviceTerm = preview.querySelector(".services-label");
  const serviceValue = preview.querySelector(".services-value");
  const services = preview.querySelector('[data-field="services"]');
  services.replaceChildren();
  for (const service of offer.ancillary_services) {
    const item = document.createElement("li");
    item.textContent = `${service.name}${service.description ? ` — ${service.description}` : ""}: ${money(service.cost, offer.currency)}`;
    services.append(item);
  }
  serviceTerm.hidden = offer.ancillary_services.length === 0;
  serviceValue.hidden = offer.ancillary_services.length === 0;

  const additionalTerm = preview.querySelector(".additional-label");
  const additionalValue = preview.querySelector(".additional-value");
  additionalValue.textContent = offer.additional_information || "";
  additionalTerm.hidden = !offer.additional_information;
  additionalValue.hidden = !offer.additional_information;

  preview.hidden = false;
  placeholder.hidden = true;
  printButton.disabled = false;
}

mode.addEventListener("change", updatePricingFields);
replacementToggle.addEventListener("change", updateReplacementFields);
document.querySelector("#add-service").addEventListener("click", addServiceRow);
printButton.addEventListener("click", () => window.print());

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!form.reportValidity()) return;

  message.textContent = "";
  const submitButton = form.querySelector('button[type="submit"]');
  submitButton.disabled = true;
  submitButton.textContent = "Preparing offer…";
  try {
    const response = await fetch("/api/v1/repair-offers/preview", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(readOffer()),
    });
    const result = await response.json();
    if (!response.ok) {
      message.textContent = (result.detail || [])
        .map((error) => `${error.loc.slice(1).map(String).join(" ")}: ${error.msg}`)
        .join(" · ") || "Please check the offer details and try again.";
      return;
    }
    renderPreview(result);
  } catch {
    message.textContent = "Could not reach the local API. Check the connection and try again.";
  } finally {
    submitButton.disabled = false;
    submitButton.innerHTML = 'Create repair offer <span aria-hidden="true">↗</span>';
  }
});

updatePricingFields();
updateReplacementFields();
