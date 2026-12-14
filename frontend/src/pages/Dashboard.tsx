import { useState } from "react";
import Header from "../components/common/Header";
import ToysList from "../components/dashboard/ToysList";
import SuppliersList from "../components/dashboard/SuppliersList";
import DashboardSummary from "../components/dashboard/DashboardSummary";

function Dashboard() {
  const [activeTab, setActiveTab] = useState<"toys" | "suppliers">("toys");
  const [refreshKey, setRefreshKey] = useState(0);

  function handleFlagChange() {
    setRefreshKey((previous) => previous + 1);
  }

  return (
    <>
      <Header />

      <div className="container mt-4">
        <h2 className="mb-4">Dashboard</h2>

        <DashboardSummary refreshKey={refreshKey} />

        <div className="nav nav-tabs mb-4">
          <button
            className={`nav-link ${activeTab === "toys" ? "active" : ""}`}
            onClick={() => setActiveTab("toys")}
          >
            My Toys
          </button>

          <button
            className={`nav-link ${activeTab === "suppliers" ? "active" : ""}`}
            onClick={() => setActiveTab("suppliers")}
          >
            My Suppliers
          </button>
        </div>

        {activeTab === "toys" ? (
          <ToysList />
        ) : (
          <SuppliersList onFlagChange={handleFlagChange} />
        )}
      </div>
    </>
  );
}

export default Dashboard;