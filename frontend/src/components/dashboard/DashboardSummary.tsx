import { useState, useEffect } from "react";
import type { Toy, Supplier } from "../../types";
import SummaryCard from "./SummaryCard";

type DashboardSummaryProps = {
  refreshKey: number;
};

export default function DashboardSummary({
  refreshKey,
}: DashboardSummaryProps) {
  const [summary, setSummary] = useState({
    totalToys: 0,
    affectedToys: 0,
    flaggedSuppliers: 0,
  });

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;

    async function fetchSummary() {
      setLoading(true);
      setError("");

      try {
        const [toysResponse, suppliersResponse] = await Promise.all([
          fetch("/api/toys", { credentials: "include" }),
          fetch("/api/suppliers", { credentials: "include" }),
        ]);

        if (!toysResponse.ok || !suppliersResponse.ok) {
          throw new Error("Unable to load summary");
        }

        const toys: Toy[] = await toysResponse.json();
        const suppliers: Supplier[] = await suppliersResponse.json();

        if (!cancelled) {
          setSummary({
            totalToys: toys.length,
            affectedToys: toys.filter((toy) => toy.is_affected).length,
            flaggedSuppliers: suppliers.filter(
              (supplier) => supplier.is_flagged
            ).length,
          });
        }
      } catch {
        if (!cancelled) {
          setError("Unable to load dashboard summary.");
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    fetchSummary();

    return () => {
      cancelled = true;
    };
  }, [refreshKey]);

  if (loading) {
    return (
      <div className="mb-4 text-muted">Loading summary...</div>
    );
  }

  if (error) {
    return <div className="alert alert-danger">{error}</div>;
  }

  return (
    <div className="row g-3 mb-4">
      <SummaryCard
        title="Total Toys"
        value={summary.totalToys}
        color="primary"
      />

      <SummaryCard
        title="Affected Toys"
        value={summary.affectedToys}
        color="danger"
      />

      <SummaryCard
        title="Flagged Suppliers"
        value={summary.flaggedSuppliers}
        color="danger"
      />
    </div>
  );
}