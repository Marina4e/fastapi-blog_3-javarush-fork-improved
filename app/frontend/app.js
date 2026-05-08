const api = {
  health: "/health",
  ready: "/ready",
  login: "/auth/login",
  me: "/auth/users/me",
  articles: "/api/articles",
};

let accessToken = "";

const elements = {
  statusText: document.querySelector("#statusText"),
  checkStatusBtn: document.querySelector("#checkStatusBtn"),
  loginForm: document.querySelector("#loginForm"),
  authState: document.querySelector("#authState"),
  meBtn: document.querySelector("#meBtn"),
  articleForm: document.querySelector("#articleForm"),
  clearFormBtn: document.querySelector("#clearFormBtn"),
  loadArticlesBtn: document.querySelector("#loadArticlesBtn"),
  articlesList: document.querySelector("#articlesList"),
  resultBox: document.querySelector("#resultBox"),
  clearResultBtn: document.querySelector("#clearResultBtn"),
};

function showResult(data) {
  elements.resultBox.textContent = typeof data === "string" ? data : JSON.stringify(data, null, 2);
}

function showError(error) {
  showResult({
    error: true,
    message: error.message || "Невідома помилка",
  });
}

async function requestJson(url, options = {}) {
  const response = await fetch(url, options);
  const contentType = response.headers.get("content-type") || "";
  const hasJson = contentType.includes("application/json");
  const data = hasJson ? await response.json() : null;

  if (!response.ok) {
    const detail = data?.detail || response.statusText;
    throw new Error(`${response.status} ${detail}`);
  }

  return data;
}

async function checkStatus() {
  try {
    const [health, ready] = await Promise.all([requestJson(api.health), requestJson(api.ready)]);
    elements.statusText.textContent = `Backend: ${health.status}. База даних: ${ready.status}.`;
    showResult({ health, ready });
  } catch (error) {
    elements.statusText.textContent = "Backend або база даних зараз недоступні.";
    showError(error);
  }
}

async function login(event) {
  event.preventDefault();

  const form = new FormData(elements.loginForm);
  const body = new URLSearchParams(form);

  try {
    const data = await requestJson(api.login, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body,
    });

    accessToken = data.access_token;
    elements.authState.textContent = "Токен отримано";
    elements.authState.classList.add("ok");
    showResult(data);
  } catch (error) {
    accessToken = "";
    elements.authState.textContent = "Помилка входу";
    elements.authState.classList.remove("ok");
    showError(error);
  }
}

async function checkCurrentUser() {
  if (!accessToken) {
    showResult("Спочатку натисни кнопку 'Увійти', щоб отримати JWT-токен.");
    return;
  }

  try {
    const data = await requestJson(api.me, {
      headers: { Authorization: `Bearer ${accessToken}` },
    });
    showResult(data);
  } catch (error) {
    showError(error);
  }
}

function articlePayloadFromForm() {
  const form = new FormData(elements.articleForm);
  return {
    name: form.get("name"),
    body: form.get("body") || null,
    user_id: Number(form.get("user_id")),
  };
}

async function createArticle(event) {
  event.preventDefault();

  try {
    const data = await requestJson(api.articles, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(articlePayloadFromForm()),
    });
    showResult(data);
    elements.articleForm.reset();
    document.querySelector("#userId").value = "1";
    await loadArticles();
  } catch (error) {
    showError(error);
  }
}

async function loadArticles() {
  try {
    const articles = await requestJson(api.articles);
    renderArticles(articles);
    showResult(articles);
  } catch (error) {
    showError(error);
  }
}

function renderArticles(articles) {
  if (!articles.length) {
    elements.articlesList.innerHTML = "<p>Статей поки що немає.</p>";
    return;
  }

  elements.articlesList.innerHTML = articles.map((article) => articleTemplate(article)).join("");
}

function articleTemplate(article) {
  const safeName = escapeHtml(article.name);
  const safeBody = escapeHtml(article.body || "Текст статті порожній.");

  return `
    <article class="article-item" data-id="${article.id}">
      <header>
        <div>
          <h3>${safeName}</h3>
          <div class="article-meta">ID: ${article.id} | User ID: ${article.user_id}</div>
        </div>
      </header>
      <p>${safeBody}</p>
      <div class="article-actions">
        <button type="button" class="secondary" data-action="edit" data-id="${article.id}">Редагувати текст</button>
        <button type="button" class="danger" data-action="delete" data-id="${article.id}">Видалити</button>
      </div>
    </article>
  `;
}

async function handleArticleClick(event) {
  const button = event.target.closest("button[data-action]");
  if (!button) {
    return;
  }

  const articleId = button.dataset.id;
  const action = button.dataset.action;

  if (action === "edit") {
    await updateArticleBody(articleId);
  }

  if (action === "delete") {
    await deleteArticle(articleId);
  }
}

async function updateArticleBody(articleId) {
  const body = window.prompt("Введи новий текст статті:");
  if (body === null) {
    return;
  }

  try {
    const data = await requestJson(`${api.articles}/${articleId}`, {
      method: "PATCH",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ body }),
    });
    showResult(data);
    await loadArticles();
  } catch (error) {
    showError(error);
  }
}

async function deleteArticle(articleId) {
  const confirmed = window.confirm(`Видалити статтю з ID ${articleId}?`);
  if (!confirmed) {
    return;
  }

  try {
    const response = await fetch(`${api.articles}/${articleId}`, { method: "DELETE" });
    if (!response.ok) {
      throw new Error(`${response.status} ${response.statusText}`);
    }
    showResult(`Статтю з ID ${articleId} видалено. Сервер повернув 204 No Content.`);
    await loadArticles();
  } catch (error) {
    showError(error);
  }
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

elements.checkStatusBtn.addEventListener("click", checkStatus);
elements.loginForm.addEventListener("submit", login);
elements.meBtn.addEventListener("click", checkCurrentUser);
elements.articleForm.addEventListener("submit", createArticle);
elements.clearFormBtn.addEventListener("click", () => {
  elements.articleForm.reset();
  document.querySelector("#userId").value = "1";
});
elements.loadArticlesBtn.addEventListener("click", loadArticles);
elements.articlesList.addEventListener("click", handleArticleClick);
elements.clearResultBtn.addEventListener("click", () => showResult("Результат очищено."));

checkStatus();
loadArticles();
