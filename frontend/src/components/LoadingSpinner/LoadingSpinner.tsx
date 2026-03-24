export default function LoadingSpinner({ fullPage = false }: { fullPage?: boolean }) {
  if (fullPage) {
    return (
      <div className="page-loading">
        <div className="spinner" />
      </div>
    );
  }
  return <div className="spinner" />;
}
