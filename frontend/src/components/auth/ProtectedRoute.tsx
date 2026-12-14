import type { ReactNode } from "react";
import { useAuth } from "../../context/useAuth";
import { Navigate } from "react-router-dom";
import { ROUTES } from "../../routes";

export default function ProtectedRoute({ children }: { children: ReactNode }) {
  const { user } = useAuth();

  if (!user) {
    return <Navigate to={ROUTES.LOGIN} replace />;
  }

  return children;
}