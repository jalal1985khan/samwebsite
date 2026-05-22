import { createFileRoute } from "@tanstack/react-router";
import { motion } from "motion/react";
import { Calendar, MapPin, Users } from "lucide-react";
import { Navbar } from "@/components/Navbar";
import { Footer } from "@/components/Footer";
import hiking from "@/assets/interest-hiking.jpg";
import boardgames from "@/assets/interest-boardgames.jpg";
import cooking from "@/assets/interest-cooking.jpg";
import bookclub from "@/assets/interest-bookclub.jpg";
import yoga from "@/assets/interest-yoga.jpg";
import art from "@/assets/interest-art.jpg";

export const Route = createFileRoute("/events")({
  head: () => ({
    meta: [
      { title: "Upcoming events — Kindred" },
      { name: "description", content: "Browse hand-picked friendship meetups happening in your city this week." },
      { property: "og:title", content: "Upcoming events — Kindred" },
      { property: "og:description", content: "Hand-picked meetups happening this week." },
    ],
  }),
  component: EventsPage,
});

const events = [
  { img: hiking, title: "Sunrise hike + brunch", date: "Sat, Jun 6 · 6:30 AM", city: "Brooklyn, NY", going: 8, max: 10, tag: "Outdoor" },
  { img: boardgames, title: "Strategy game night", date: "Thu, Jun 11 · 7:00 PM", city: "Austin, TX", going: 6, max: 8, tag: "Cozy" },
  { img: cooking, title: "Hands-on pasta workshop", date: "Sun, Jun 14 · 5:00 PM", city: "Chicago, IL", going: 9, max: 10, tag: "Foodie" },
  { img: bookclub, title: "Speculative fiction club", date: "Tue, Jun 16 · 7:30 PM", city: "Seattle, WA", going: 5, max: 8, tag: "Quiet" },
  { img: yoga, title: "Park yoga + coffee", date: "Sat, Jun 20 · 9:00 AM", city: "San Diego, CA", going: 12, max: 15, tag: "Wellness" },
  { img: art, title: "First Friday gallery walk", date: "Fri, Jul 3 · 6:00 PM", city: "Portland, OR", going: 7, max: 12, tag: "Creative" },
];

function EventsPage() {
  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      <section className="pt-36 pb-16 px-6 max-w-7xl mx-auto">
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}>
          <span className="text-sm font-semibold text-primary uppercase tracking-wider">This month</span>
          <h1 className="font-display text-5xl md:text-7xl mt-3 leading-[1]">
            Upcoming <span className="text-gradient">meetups</span>.
          </h1>
          <p className="text-lg text-muted-foreground mt-5 max-w-xl">
            Small groups, curated hosts, real-life moments. Reserve a spot below.
          </p>
        </motion.div>
      </section>

      <section className="max-w-7xl mx-auto px-6 pb-24 grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        {events.map((e, i) => (
          <motion.article
            key={e.title}
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            transition={{ delay: (i % 3) * 0.1 }}
            whileHover={{ y: -6 }}
            className="bg-card rounded-3xl overflow-hidden border border-border shadow-soft hover:shadow-glow transition-shadow"
          >
            <div className="relative aspect-[4/3] overflow-hidden">
              <img src={e.img} alt={e.title} width={800} height={600} loading="lazy" className="w-full h-full object-cover hover:scale-110 transition-transform duration-700" />
              <span className="absolute top-4 left-4 px-3 py-1 rounded-full bg-background/95 text-xs font-semibold">{e.tag}</span>
            </div>
            <div className="p-6">
              <h3 className="font-display text-2xl mb-3">{e.title}</h3>
              <div className="space-y-2 text-sm text-muted-foreground mb-5">
                <div className="flex items-center gap-2"><Calendar className="w-4 h-4 text-primary" />{e.date}</div>
                <div className="flex items-center gap-2"><MapPin className="w-4 h-4 text-primary" />{e.city}</div>
                <div className="flex items-center gap-2"><Users className="w-4 h-4 text-primary" />{e.going}/{e.max} going</div>
              </div>
              <button className="w-full py-3 rounded-full bg-foreground text-background font-semibold hover:scale-[1.02] transition-transform">
                Reserve a spot
              </button>
            </div>
          </motion.article>
        ))}
      </section>
      <Footer />
    </div>
  );
}
