export function Footer() {
  return (
    <footer className="bg-foreground text-background mt-32">
      <div className="max-w-7xl mx-auto px-6 py-16">
        <div className="grid md:grid-cols-4 gap-10">
          <div>
            <div className="flex items-center gap-2 mb-4">
              <div className="w-9 h-9 rounded-xl bg-gradient-warm flex items-center justify-center font-display text-xl">k</div>
              <span className="font-display text-2xl">kindred</span>
            </div>
            <p className="text-background/60 text-sm leading-relaxed">
              Real friendships, built around the things you love doing.
            </p>
          </div>
          {[
            { title: "Explore", items: ["Events", "Interests", "Cities", "Hosts"] },
            { title: "Company", items: ["About", "Careers", "Press", "Contact"] },
            { title: "Help", items: ["Safety", "Guidelines", "Support", "Privacy"] },
          ].map((col) => (
            <div key={col.title}>
              <h4 className="font-semibold mb-4">{col.title}</h4>
              <ul className="space-y-2 text-sm text-background/60">
                {col.items.map((i) => (
                  <li key={i}><a href="#" className="hover:text-background transition-colors">{i}</a></li>
                ))}
              </ul>
            </div>
          ))}
        </div>
        <div className="mt-12 pt-8 border-t border-background/10 flex flex-col md:flex-row justify-between gap-4 text-sm text-background/50">
          <span>© 2026 Kindred. Made for finding your people.</span>
          <span>Crafted with warmth.</span>
        </div>
      </div>
    </footer>
  );
}
