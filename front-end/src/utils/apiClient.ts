export const BASE_URL =
  import.meta.env.VITE_API_URL ||
  (import.meta.env.PROD || (typeof window !== "undefined" && !window.location.hostname.includes("localhost"))
    ? "https://apply-agent.onrender.com"
    : "http://localhost:8000");

interface ApiOptions extends RequestInit {
  retries?: number;
  retryDelay?: number;
}

export const apiCall = async (endpoint: string, options: ApiOptions = {}) => {
  const { retries = 2, retryDelay = 500, ...fetchOptions } = options;
  const token = typeof window !== "undefined" ? localStorage.getItem("access_token") : null;
  
  const headers = new Headers(fetchOptions.headers || {});
  if (token) {
    headers.set("Authorization", `Bearer ${token}`);
  }
  
  // Only set content type if not sending file/multipart data
  if (fetchOptions.body && !(fetchOptions.body instanceof FormData)) {
    if (!headers.has("Content-Type")) {
      headers.set("Content-Type", "application/json");
    }
  }

  const cleanEndpoint = endpoint.startsWith("/") ? endpoint : `/${endpoint}`;
  const url = `${BASE_URL}${cleanEndpoint}`;

  let attempt = 0;
  while (attempt <= retries) {
    try {
      const response = await fetch(url, {
        ...fetchOptions,
        headers,
      });

      if (!response.ok) {
        let errorMsg = response.statusText;
        try {
          const errData = await response.json();
          errorMsg = errData.detail || errData.message || errorMsg;
        } catch (e) {
          // ignore
        }
        throw new Error(`Error ${response.status}: ${errorMsg}`);
      }

      return await response.json();
    } catch (err: any) {
      attempt++;
      // Don't retry client 4xx errors except 408/429
      if (err.message && err.message.startsWith("Error 4") && !err.message.includes("408") && !err.message.includes("429")) {
        throw err;
      }
      if (attempt > retries) {
        throw err;
      }
      // Wait before retrying (exponential backoff)
      await new Promise((resolve) => setTimeout(resolve, retryDelay * Math.pow(2, attempt - 1)));
    }
  }
};

