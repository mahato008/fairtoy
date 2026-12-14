export const ROUTES = {
  HOME: "/",
  LOGIN: "/login",
  DASHBOARD: "/dashboard",
  TOY_DETAILS: "/toys/:toy_id",

  toyDetails: (toyId: string) =>
    `/toys/${encodeURIComponent(toyId)}`,
};