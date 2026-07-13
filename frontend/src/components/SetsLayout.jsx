// Two-column shell: Set 1 (set_a) on the left, Set 2 (set_b) on the right (stacks on narrow screens).
// Used across scoring + variants so set segregation is explicit and consistent. `renderItems(label)`
// returns the content for that set's column. For a single-set run, pass `only` ("set_a"|"set_b") to
// render just that one column full-width (no empty second set; Feature 6).
export default function SetsLayout({ renderItems, leftLabel = "Set 1", rightLabel = "Set 2", only }) {
  if (only) {
    return (
      <div className="sets-1col">
        <section className="set-col">
          <header className="set-col-head set-col-a">{only === "set_b" ? rightLabel : leftLabel}</header>
          <div className="set-col-body">{renderItems(only)}</div>
        </section>
      </div>
    );
  }
  return (
    <div className="sets-2col">
      <section className="set-col">
        <header className="set-col-head set-col-a">{leftLabel}</header>
        <div className="set-col-body">{renderItems("set_a")}</div>
      </section>
      <section className="set-col">
        <header className="set-col-head set-col-b">{rightLabel}</header>
        <div className="set-col-body">{renderItems("set_b")}</div>
      </section>
    </div>
  );
}
