import { useState, useEffect } from "react";
import type { Supplier } from "../../types";
import ConfirmationDialog from "../common/ConfirmationDialog";

type SuppliersListProps = {
  onFlagChange: () => void;
};

export default function SuppliersList({ onFlagChange }: SuppliersListProps) {
  const [suppliers, setSuppliers] = useState<Supplier[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [updating, setUpdating] = useState(false);
  const [selectedSupplier, setSelectedSupplier] = useState<Supplier | null>(null);

  useEffect(() => {
    let cancelled = false;

    async function fetchSuppliers() {
      try {
        const response = await fetch("/api/suppliers", {
          credentials: "include",
        });

        if (!response.ok) throw new Error("Unable to fetch suppliers");
        const data: Supplier[] = await response.json();

        if (!cancelled) setSuppliers(data);
      } catch {
        if (!cancelled) setError("Unable to load suppliers. Please try again.");
      } finally {
        if (!cancelled) setLoading(false);
      }
    }

    fetchSuppliers();

    return () => {
      cancelled = true;
    };
  }, []);

  async function handleToggleFlag(supplier: Supplier) {
    setUpdating(true);

    try {
      const response = await fetch(
        `/api/suppliers/${supplier.supplier_id}/flag`,
        {
          method: supplier.is_flagged ? "DELETE" : "PUT",
          credentials: "include",
        },
      );

      if (!response.ok) throw new Error("Unable to update supplier");

      setSuppliers((previousSuppliers) =>
        previousSuppliers.map((item) =>
          item.supplier_id === supplier.supplier_id
            ? { ...item, is_flagged: !supplier.is_flagged }
            : item,
        ),
      );

      onFlagChange();
    } catch {
      alert("Unable to update supplier. Please try again.");
    } finally {
      setUpdating(false);
    }
  }

  if (loading) {
    return (
      <div className="spinner-border text-primary" role="status">
        <span className="visually-hidden">Loading suppliers...</span>
      </div>
    );
  }

  if (error) return <div className="alert alert-danger">{error}</div>;

  return (
    <>
      <h4 className="mb-3">My Suppliers ({suppliers.length})</h4>

      {suppliers.length === 0 ? (
        <p>No suppliers found.</p>
      ) : (
        <div className="table-responsive scrollable-table">
          <table className="table table-bordered table-hover bg-white">
            <thead className="table-light">
              <tr>
                <th>Supplier ID</th>
                <th>Supplier Name</th>
                <th>HQ Country</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>

            <tbody>
              {suppliers.map((supplier) => (
                <tr key={supplier.supplier_id}>
                  <td>{supplier.supplier_id}</td>
                  <td>{supplier.supplier_name}</td>
                  <td>{supplier.hq_country}</td>

                  <td>
                    <span
                      className={`badge ${
                        supplier.is_flagged ? "bg-danger" : "bg-secondary"
                      }`}
                    >
                      {supplier.is_flagged ? "Flagged" : "Not flagged"}
                    </span>
                  </td>

                  <td>
                    <button
                      className={`btn btn-sm ${
                        supplier.is_flagged
                          ? "btn-outline-secondary"
                          : "btn-outline-danger"
                      }`}
                      disabled={updating}
                      onClick={() => setSelectedSupplier(supplier)}
                    >
                      {supplier.is_flagged ? "Unflag" : "Flag"}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {selectedSupplier && (
  <ConfirmationDialog
    title={selectedSupplier.is_flagged
      ? "Unflag this supplier?"
      : "Flag this supplier?"}
    message={selectedSupplier.is_flagged
      ? `Unflagging ${selectedSupplier.supplier_name} may remove the affected status from connected toys.`
      : `Flagging ${selectedSupplier.supplier_name} will mark connected toys as affected.`}
    confirmText={selectedSupplier.is_flagged
      ? "Unflag supplier"
      : "Flag supplier"}
    confirmColor={selectedSupplier.is_flagged ? "secondary" : "danger"}
    onCancel={() => setSelectedSupplier(null)}
    onConfirm={() => {
      handleToggleFlag(selectedSupplier);
      setSelectedSupplier(null);
    }}
  />
)}
    </>
  );
}