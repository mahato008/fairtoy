type ConfirmationDialogProps = {
  title: string;
  message: string;
  confirmText: string;
  onConfirm: () => void;
  onCancel: () => void;
  confirmColor?: "danger" | "secondary";
};

export default function ConfirmationDialog({
  title,
  message,
  confirmText,
  onConfirm,
  onCancel,
  confirmColor = "danger",
}: ConfirmationDialogProps) {
  return (
    <div
      className="modal d-block bg-dark bg-opacity-50"
      role="dialog"
      aria-modal="true"
      aria-label={title}
    >
      <div className="modal-dialog modal-dialog-centered">
        <div className="modal-content p-4">
          <h5>{title}</h5>

          <p>{message}</p>
          <p>Are you sure you want to continue?</p>

          <div className="d-flex justify-content-end gap-2">
            <button className="btn btn-outline-secondary" onClick={onCancel}>
              Cancel
            </button>

            <button className={`btn btn-${confirmColor}`} onClick={onConfirm}>
              {confirmText}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}