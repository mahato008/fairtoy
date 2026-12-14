import { useState, useEffect } from "react";
import type { Toy } from "../../types";
import { Link } from "react-router-dom";
import { ROUTES } from "../../routes";

export default function ToysList() {
  const [toys, setToys] = useState<Toy[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [affectedOnly, setAffectedOnly] = useState(false);

  useEffect(() => {
    let cancelled = false;

    async function fetchToys() {
      setLoading(true);
      setError("");

      try {
        const response = await fetch(`/api/toys?affected=${affectedOnly}`, {
          credentials: "include",
        });

        if (!response.ok) {
          throw new Error("Unable to fetch toys");
        }

        const data: Toy[] = await response.json();

        if (!cancelled) {
          setToys(data);
        }
      } catch {
        if (!cancelled) {
          setError("Unable to load toys. Please try again.");
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    }

    fetchToys();

    return () => {
      cancelled = true;
    };
  }, [affectedOnly]);

  return (
    <>
      <div className="d-flex justify-content-between align-items-center mb-3">
        <h4 className="mb-0">My Toys ({toys.length})</h4>

        <select
          className="form-select w-auto"
          aria-label="Filter toys"
          value={affectedOnly ? "affected" : "all"}
          onChange={(e) => setAffectedOnly(e.target.value === "affected")}
        >
          <option value="all">All Toys</option>
          <option value="affected">Affected Toys</option>
        </select>
      </div>

      {loading ? (
        <div className="spinner-border text-primary" role="status">
          <span className="visually-hidden">Loading toys...</span>
        </div>
      ) : error ? (
        <div className="alert alert-danger">{error}</div>
      ) : toys.length === 0 ? (
        <p>{affectedOnly ? "No affected toys found." : "No toys found."}</p>
      ) : (
        <div className="table-responsive scrollable-table">
          <table className="table table-bordered table-hover bg-white">
            <thead className="table-light">
              <tr>
                <th>Toy ID</th>
                <th>Toy Name</th>
                <th>Retail Price</th>
                <th>Units per Year</th>
                <th>Status</th>
                <th>Action</th>
              </tr>
            </thead>

            <tbody>
              {toys.map((toy) => (
                <tr key={toy.toy_id}>
                  <td>{toy.toy_id}</td>
                  <td>{toy.toy_name}</td>
                  <td>${Number(toy.retail_price_usd).toFixed(2)}</td>
                  <td>{toy.units_per_year.toLocaleString()}</td>

                  <td>
                    <span
                      className={`badge ${
                        toy.is_affected ? "bg-danger" : "bg-secondary"
                      }`}
                    >
                      {toy.is_affected ? "Affected" : "No known exposure"}
                    </span>
                  </td>

                  <td>
                    <Link
                      to={ROUTES.toyDetails(toy.toy_id)}
                      className="btn btn-outline-primary btn-sm"
                    >
                      View Details
                    </Link>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </>
  );
}
