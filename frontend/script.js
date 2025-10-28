const API_URL = "http://127.0.0.1:5000/api/check_price";
let products = JSON.parse(localStorage.getItem("products")) || [];

const loading = document.getElementById("loading");

// Ürün ekleme
document.getElementById("addProductForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const name = document.getElementById("productName").value.trim();
  const site = document.getElementById("siteSelect").value;
  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value.trim();

  if (!name || !email || !password) {
    alert("⚠️ Lütfen tüm alanları doldurun!");
    return;
  }

  const newProduct = {
    name,
    site,
    email,
    password,
    last_price: "-",
    history: []
  };

  products.push(newProduct);
  saveProducts();
  updateTable();
  alert(`✅ ${name} ürünü ${site} sitesinden takip edilmeye başlandı!`);
  e.target.reset();
});

// Tabloyu güncelle
function updateTable() {
  const tbody = document.getElementById("productTableBody");
  tbody.innerHTML = "";

  products.forEach((p, i) => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${p.name}</td>
      <td>${p.site}</td>
      <td>${p.last_price}</td>
      <td><button onclick="showHistory(${i})">Geçmiş</button></td>
      <td>
        <button onclick="checkPrice(${i})">Kontrol Et</button>
        <button onclick="removeProduct(${i})" style="background:red;">Sil</button>
      </td>
    `;
    tbody.appendChild(row);
  });
}

// Fiyat kontrol
async function checkPrice(i) {
  const p = products[i];
  showLoading(true);
  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(p),
    });
    const data = await res.json();

    if (data.price) {
      const old = p.last_price;
      p.last_price = data.price;
      p.history.push(data.price);

      if (old !== "-" && old != data.price) {
        alert(`💸 ${p.name} fiyatı değişti!\n${old} TL → ${data.price} TL`);
      }

      saveProducts();
      updateTable();
    } else {
      alert("❌ Fiyat alınamadı!");
    }
  } catch (err) {
    console.error(err);
    alert("⚠️ Sunucuya bağlanılamadı!");
  }
  showLoading(false);
}

function showLoading(show) {
  loading.classList.toggle("hidden", !show);
}

function removeProduct(i) {
  if (confirm("Silmek istiyor musun?")) {
    products.splice(i, 1);
    saveProducts();
    updateTable();
  }
}

function showHistory(i) {
  const p = products[i];
  if (!p.history.length) {
    alert("Henüz geçmiş yok!");
    return;
  }
  alert(`📈 ${p.name} fiyat geçmişi:\n${p.history.join(" → ")} TL`);
}

function saveProducts() {
  localStorage.setItem("products", JSON.stringify(products));
}

updateTable();
setInterval(() => products.forEach((_, i) => checkPrice(i)), 1800000);
