type SummaryCardProps = {
  title: string;
  value: number;
  color: string;
};

export default function SummaryCard({
  title,
  value,
  color,
}: SummaryCardProps) {
  return (
    <div className="col-md-4">
      <div className="card h-100 shadow-sm">
        <div className="card-body">
          <h6 className="text-muted">{title}</h6>
          <h2 className={`text-${color} mb-0`}>
            {value}
          </h2>
        </div>
      </div>
    </div>
  );
}