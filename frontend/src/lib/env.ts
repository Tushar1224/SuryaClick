const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL?.trim();

export const env = {
  apiBaseUrl: apiBaseUrl || "http://127.0.0.1:8000",
};
