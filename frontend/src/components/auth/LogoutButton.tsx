import { useAuth } from "../../context/useAuth";

export default function LogoutButton() {
  const { setUser } = useAuth();

  async function handleLogout() {
    try {
      const response = await fetch("/api/auth/logout", {
        method: "POST",
        credentials: "include",
      });

      if (!response.ok) {
        throw new Error("Logout failed");
      }

      setUser(null);
    } catch {
      alert("Unable to logout. Please try again.");
    }
  }

  return (
    <button
      className="btn btn-outline-danger"
      onClick={handleLogout}
    >
      Logout
    </button>
  );
}