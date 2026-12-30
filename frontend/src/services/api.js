import axios from "axios";

const API_BASE_URL = "/api";

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

export const getCustomers = (params = {}) =>
  api.get("/customers", { params });

export const getCustomer = (id) => api.get(`/customers/${id}`);

export const getAnalyticsOverview = () => api.get("/analytics/overview");

export const getPriorities = () => api.get("/analytics/priorities");

export const askAI = (question) => api.post("/ai/ask", { question });
