import { useState, useEffect } from "react";
import { useParams, Link } from "react-router-dom";
import Header from "../components/common/Header";
import type { ToyDetail } from "../types";
import { ROUTES } from "../routes";

export default function ToyDetails() {
  const { toy_id } = useParams();

  const [toy, setToy] = useState<ToyDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;

    async function fetchToyDetails() {
      setLoading(true);
      setError("");

      try {
        const response = await fetch(`/api/toys/${toy_id}`, {
          credentials: "include",
        });

        if (!response.ok) {
          throw new Error("Unable to fetch toy details");
        }

        const data: ToyDetail = await response.json();

        if (!cancelled) {
          setToy(data);
        }
      } catch {
        if (!cancelled) {
          setError("Unable to load toy details.");
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    fetchToyDetails();

    return () => {
      cancelled = true;
    };
  }, [toy_id]);

  return (
    <>
      <Header />

      <div className="container mt-2">
        {loading ? (
          <div className="spinner-border text-primary" role="status">
            <span className="visually-hidden">Loading...</span>
          </div>
        ) : error ? (
          <div className="alert alert-danger">{error}</div>
        ) : toy ? (
          <>
            {/* Toy name and back button */}
            <div className="d-flex justify-content-between align-items-center flex-wrap gap-2 mb-2">
              <h2 className="mb-0">{toy.toy_name}</h2>

              <Link
                to={ROUTES.DASHBOARD}
                className="btn btn-outline-secondary btn-sm"
              >
                Back to Dashboard
              </Link>
            </div>

            {/* Exposure status */}
            <div
              className={`alert py-2 mb-2 ${
                toy.is_affected
                  ? "alert-danger"
                  : "alert-secondary"
              }`}
            >
              {toy.is_affected
                ? "Affected: This toy has a supply path to a flagged supplier."
                : "No known exposure to flagged suppliers."}
            </div>

            {/* Compact toy information */}
            <div className="card p-3 mb-3">
              <div className="row g-2">
                <div className="col-md-4">
                  <div className="text-muted">Toy ID</div>
                  <strong>{toy.toy_id}</strong>
                </div>

                <div className="col-md-4">
                  <div className="text-muted">Retail Price</div>
                  <strong>
                    ${Number(toy.retail_price_usd).toFixed(2)}
                  </strong>
                </div>

                <div className="col-md-4">
                  <div className="text-muted">Units per Year</div>
                  <strong>
                    {toy.units_per_year.toLocaleString()}
                  </strong>
                </div>
              </div>
            </div>

            {/* Consolidated parts and suppliers table */}
            <h4 className="mb-2">
              Parts and Suppliers ({toy.parts.length})
            </h4>

            <div className="table-responsive scrollable-table">
              <table className="table table-bordered table-hover bg-white align-middle mb-0">
                <thead className="table-light">
                  <tr>
                    <th>Part</th>
                    <th>Qty</th>
                    <th>Factory</th>
                    <th>Supplier</th>
                    <th>Unit Cost</th>
                    <th>Status</th>
                  </tr>
                </thead>

                <tbody>
                  {toy.parts.map((part) =>
                    part.sources.length === 0 ? (
                      <tr key={part.part_id}>
                        <td>
                          {part.part_name}
                          <div className="small text-muted">
                            {part.part_id}
                          </div>
                        </td>
                        <td>{part.quantity}</td>
                        <td colSpan={4}>No known sources.</td>
                      </tr>
                    ) : (
                      part.sources.map((source) => (
                        <tr
                          key={`${part.part_id}-${source.factory_id}`}
                          className={
                            source.is_flagged ? "table-danger" : ""
                          }
                        >
                          <td>
                            {part.part_name}
                            <div className="small text-muted">
                              {part.part_id}
                            </div>
                          </td>

                          <td>{part.quantity}</td>
                          <td>{source.factory_name}</td>
                          <td>{source.supplier_name}</td>

                          <td>
                            ${Number(source.unit_cost_usd).toFixed(2)}
                          </td>

                          <td>
                            <span
                              className={`badge ${
                                source.is_flagged
                                  ? "bg-danger"
                                  : "bg-secondary"
                              }`}
                            >
                              {source.is_flagged
                                ? "Flagged"
                                : "Not flagged"}
                            </span>
                          </td>
                        </tr>
                      ))
                    ),
                  )}

                  {toy.parts.length === 0 && (
                    <tr>
                      <td colSpan={6}>No parts found.</td>
                    </tr>
                  )}
                </tbody>
              </table>
            </div>

            <small className="text-muted">
              Quantity represents the required quantity per toy,
              not the quantity purchased from each supplier.
            </small>
          </>
        ) : (
          <p>Toy not found.</p>
        )}

        {!loading && (error || !toy) && (
          <Link to={ROUTES.DASHBOARD} className="btn btn-outline-secondary mt-2">
            Back to Dashboard
          </Link>
        )}
      </div>
    </>
  );
}