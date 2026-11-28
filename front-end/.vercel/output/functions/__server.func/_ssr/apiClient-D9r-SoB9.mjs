import { n as __exportAll$1 } from "../_runtime.mjs";
//#region node_modules/.nitro/vite/services/ssr/assets/apiClient-D9r-SoB9.js
var apiClient_D9r_SoB9_exports = /* @__PURE__ */ __exportAll$1({
	n: () => apiCall,
	r: () => apiClient_exports,
	t: () => BASE_URL
});
var __defProp = Object.defineProperty;
var __exportAll = (all, no_symbols) => {
	let target = {};
	for (var name in all) __defProp(target, name, {
		get: all[name],
		enumerable: true
	});
	if (!no_symbols) __defProp(target, Symbol.toStringTag, { value: "Module" });
	return target;
};
var apiClient_exports = /* @__PURE__ */ __exportAll({
	BASE_URL: () => BASE_URL,
	apiCall: () => apiCall
});
var BASE_URL = "https://apply-agent.onrender.com";
var apiCall = async (endpoint, options = {}) => {
	const { retries = 2, retryDelay = 500, ...fetchOptions } = options;
	const token = typeof window !== "undefined" ? localStorage.getItem("access_token") : null;
	const headers = new Headers(fetchOptions.headers || {});
	if (token) headers.set("Authorization", `Bearer ${token}`);
	if (fetchOptions.body && !(fetchOptions.body instanceof FormData)) {
		if (!headers.has("Content-Type")) headers.set("Content-Type", "application/json");
	}
	const url = `${BASE_URL}${endpoint.startsWith("/") ? endpoint : `/${endpoint}`}`;
	let attempt = 0;
	while (attempt <= retries) try {
		const response = await fetch(url, {
			...fetchOptions,
			headers
		});
		if (!response.ok) {
			let errorMsg = response.statusText;
			try {
				const errData = await response.json();
				errorMsg = errData.detail || errData.message || errorMsg;
			} catch (e) {}
			throw new Error(`Error ${response.status}: ${errorMsg}`);
		}
		return await response.json();
	} catch (err) {
		attempt++;
		if (err.message && err.message.startsWith("Error 4") && !err.message.includes("408") && !err.message.includes("429")) throw err;
		if (attempt > retries) throw err;
		await new Promise((resolve) => setTimeout(resolve, retryDelay * Math.pow(2, attempt - 1)));
	}
};
//#endregion
export { apiCall as n, apiClient_D9r_SoB9_exports as r, BASE_URL as t };
