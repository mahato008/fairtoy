import { useAuth } from "../../context/useAuth";
import LogoutButton from "../auth/LogoutButton";

export default function Header() {
  const { user } = useAuth();

  return (
    <nav className="navbar bg-white border-bottom px-4 py-3">
      <span className="navbar-brand fw-bold">FairToy</span>

      <div className="d-flex align-items-center gap-3">
        <span>{user?.finisher_id}</span>
        <LogoutButton />
      </div>
    </nav>
  );
}