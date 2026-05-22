import { createFileRoute } from "@tanstack/react-router";
import { motion } from "motion/react";
import { ArrowRight, Sparkles, MapPin, Calendar, Heart, Users, Shield, Star } from "lucide-react";
import { Navbar } from "@/components/Navbar";
import { Footer } from "@/components/Footer";
import hero from "@/assets/hero-friends.jpg";
import boardgames from "@/assets/interest-boardgames.jpg";
import hiking from "@/assets/interest-hiking.jpg";
import bookclub from "@/assets/interest-bookclub.jpg";
import cooking from "@/assets/interest-cooking.jpg";
import yoga from "@/assets/interest-yoga.jpg";
import art from "@/assets/interest-art.jpg";
import a1 from "@/assets/avatar-1.jpg";
import a2 from "@/assets/avatar-2.jpg";
import a3 from "@/assets/avatar-3.jpg";

export const Route = createFileRoute("/")({
  head: () => ({
    meta: [
      { title: "Kindred — Find your people, IRL" },
      { name: "description", content: "A premium friendship meetup community. Join real-life events around the hobbies you love and meet the friends you've been looking for." },
      { property: "og:title", content: "Kindred — Find your people, IRL" },
      { property: "og:description", content: "Real friendships built around shared interests. Hiking, books, cooking, art, and more." },
      { property: "og:image", content: hero },
    ],
  }),
  component: Index,
});

const interests = [
  { img: boardgames, title: "Board game nights", count: "120+ groups", tag: "Cozy" },
  { img: hiking, title: "Sunrise hikes", count: "85+ groups", tag: "Outdoor" },
  { img: bookclub, title: "Book clubs", count: "200+ groups", tag: "Quiet" },
  { img: cooking, title: "Supper clubs", count: "60+ groups", tag: "Foodie" },
  { img: yoga, title: "Park yoga", count: "90+ groups", tag: "Wellness" },
  { img: art, title: "Gallery walks", count: "45+ groups", tag: "Creative" },
];

const steps = [
  { icon: Heart, title: "Pick what you love", text: "Choose from 30+ hobbies — from pottery to pickleball. We tune everything around your vibe." },
  { icon: Users, title: "Get matched to circles", text: "Small groups of 6-10 nearby people who share your interests and stage of life." },
  { icon: Calendar, title: "Show up to real events", text: "Hosted, curated meetups every week. No awkward small talk — there's always something to do." },
];

const testimonials = [
  { name: "Maya R.", role: "joined for hiking", img: a1, quote: "Within a month I had a real Sunday crew. Kindred actually feels like college again, but better." },
  { name: "Jordan K.", role: "joined for cooking", img: a2, quote: "Moved cities and didn't know a soul. Now I host the monthly pasta night myself." },
  { name: "Ade O.", role: "joined for book club", img: a3, quote: "The vetting is real. Every single person I've met has been thoughtful, kind, and curious." },
];

function Index() {
  return (
    <div className="min-h-screen bg-background overflow-x-clip">
      <Navbar />

      {/* HERO */}
      <section className="relative pt-32 pb-20 md:pt-40 md:pb-32">
        <div className="absolute inset-0 -z-10">
          <div className="absolute top-20 -left-32 w-[500px] h-[500px] rounded-full bg-coral/30 blur-3xl animate-float" />
          <div className="absolute top-40 right-0 w-[400px] h-[400px] rounded-full bg-plum/20 blur-3xl animate-float" style={{ animationDelay: "2s" }} />
        </div>

        <div className="max-w-7xl mx-auto px-6 grid lg:grid-cols-12 gap-12 items-center">
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.8 }}
            className="lg:col-span-7"
          >
            <motion.div
              initial={{ opacity: 0, scale: 0.9 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ delay: 0.2 }}
              className="inline-flex items-center gap-2 px-4 py-2 rounded-full bg-secondary border border-border text-sm font-medium mb-8"
            >
              <Sparkles className="w-4 h-4 text-primary" />
              <span>Now matching in 24 cities</span>
            </motion.div>

            <h1 className="font-display text-5xl md:text-7xl lg:text-8xl leading-[0.95] mb-6">
              Find your
              <br />
              <span className="text-gradient">people</span>, in
              <br />
              real life.
            </h1>

            <p className="text-lg md:text-xl text-muted-foreground max-w-xl mb-10 leading-relaxed">
              Kindred is a community for grown-ups making real friends. Pick a hobby, join a small circle, show up to events that actually feel good.
            </p>

            <div className="flex flex-wrap gap-4 mb-12">
              <motion.button
                whileHover={{ scale: 1.04 }}
                whileTap={{ scale: 0.97 }}
                className="group inline-flex items-center gap-2 px-7 py-4 rounded-full bg-foreground text-background font-semibold shadow-glow"
              >
                Find my circle
                <ArrowRight className="w-4 h-4 group-hover:translate-x-1 transition-transform" />
              </motion.button>
              <motion.button
                whileHover={{ scale: 1.04 }}
                whileTap={{ scale: 0.97 }}
                className="px-7 py-4 rounded-full border border-border bg-card font-semibold hover:bg-secondary transition-colors"
              >
                Browse events
              </motion.button>
            </div>

            <div className="flex items-center gap-6">
              <div className="flex -space-x-3">
                {[a1, a2, a3].map((src, i) => (
                  <img key={i} src={src} alt="" className="w-11 h-11 rounded-full border-2 border-background object-cover" />
                ))}
                <div className="w-11 h-11 rounded-full bg-gradient-warm border-2 border-background flex items-center justify-center text-xs font-bold text-primary-foreground">
                  +9k
                </div>
              </div>
              <div className="text-sm">
                <div className="flex items-center gap-1 text-primary mb-0.5">
                  {[...Array(5)].map((_, i) => <Star key={i} className="w-4 h-4 fill-current" />)}
                </div>
                <span className="text-muted-foreground">Loved by 9,200+ members</span>
              </div>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 1, delay: 0.3 }}
            className="lg:col-span-5 relative"
          >
            <div className="relative aspect-[4/5] rounded-[2rem] overflow-hidden shadow-glow">
              <img src={hero} alt="Friends laughing at sunset" width={1600} height={1200} className="w-full h-full object-cover" />
              <div className="absolute inset-0 bg-gradient-to-t from-plum/40 via-transparent to-transparent" />
            </div>

            <motion.div
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.8 }}
              className="absolute -left-6 top-12 bg-card rounded-2xl p-4 shadow-soft border border-border w-56 animate-float"
            >
              <div className="flex items-center gap-2 text-xs text-muted-foreground mb-1">
                <MapPin className="w-3 h-3" /> Brooklyn, NY
              </div>
              <div className="font-semibold text-sm">Sunday hike + brunch</div>
              <div className="text-xs text-primary mt-1">8 going · 2 spots left</div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 1 }}
              className="absolute -right-4 bottom-16 bg-card rounded-2xl p-4 shadow-soft border border-border w-48 animate-float"
              style={{ animationDelay: "1.5s" }}
            >
              <div className="flex -space-x-2 mb-2">
                {[a1, a2, a3].map((src, i) => (
                  <img key={i} src={src} alt="" className="w-7 h-7 rounded-full border-2 border-card object-cover" />
                ))}
              </div>
              <div className="text-xs font-semibold">Your Tuesday crew</div>
              <div className="text-xs text-muted-foreground">matched today ✨</div>
            </motion.div>
          </motion.div>
        </div>
      </section>

      {/* MARQUEE / STATS */}
      <section className="py-12 border-y border-border bg-secondary/40">
        <div className="max-w-7xl mx-auto px-6 grid grid-cols-2 md:grid-cols-4 gap-8 text-center">
          {[
            { n: "9,200+", l: "Active members" },
            { n: "24", l: "Cities" },
            { n: "1,400", l: "Events / month" },
            { n: "4.9★", l: "Member rating" },
          ].map((s, i) => (
            <motion.div
              key={s.l}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.1 }}
            >
              <div className="font-display text-4xl md:text-5xl text-gradient">{s.n}</div>
              <div className="text-sm text-muted-foreground mt-1">{s.l}</div>
            </motion.div>
          ))}
        </div>
      </section>

      {/* INTERESTS GRID */}
      <section className="py-24 md:py-32 max-w-7xl mx-auto px-6">
        <div className="flex flex-col md:flex-row md:items-end justify-between mb-14 gap-6">
          <div>
            <span className="text-sm font-semibold text-primary uppercase tracking-wider">What you'll do</span>
            <h2 className="font-display text-4xl md:text-6xl mt-3 max-w-2xl leading-tight">
              Built around the <span className="text-gradient">things you love</span>.
            </h2>
          </div>
          <p className="text-muted-foreground max-w-sm">
            From cozy nights in to weekend adventures — find a circle that matches your pace.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
          {interests.map((it, i) => (
            <motion.a
              key={it.title}
              href="#"
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, margin: "-50px" }}
              transition={{ delay: (i % 3) * 0.1, duration: 0.6 }}
              whileHover={{ y: -6 }}
              className="group relative aspect-[4/5] rounded-3xl overflow-hidden block shadow-soft"
            >
              <img
                src={it.img}
                alt={it.title}
                width={800}
                height={1000}
                loading="lazy"
                className="absolute inset-0 w-full h-full object-cover group-hover:scale-110 transition-transform duration-700"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent" />
              <div className="absolute top-4 left-4">
                <span className="px-3 py-1 rounded-full bg-background/90 backdrop-blur text-xs font-semibold">
                  {it.tag}
                </span>
              </div>
              <div className="absolute bottom-0 left-0 right-0 p-6 text-white">
                <h3 className="font-display text-2xl md:text-3xl mb-1">{it.title}</h3>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-white/80">{it.count}</span>
                  <span className="w-9 h-9 rounded-full bg-white text-foreground flex items-center justify-center group-hover:bg-primary group-hover:text-primary-foreground transition-colors">
                    <ArrowRight className="w-4 h-4" />
                  </span>
                </div>
              </div>
            </motion.a>
          ))}
        </div>
      </section>

      {/* HOW IT WORKS */}
      <section className="relative py-24 md:py-32">
        <div className="absolute inset-0 -z-10 bg-gradient-to-b from-secondary/30 via-background to-background" />
        <div className="max-w-7xl mx-auto px-6">
          <div className="text-center mb-16 max-w-3xl mx-auto">
            <span className="text-sm font-semibold text-primary uppercase tracking-wider">How it works</span>
            <h2 className="font-display text-4xl md:text-6xl mt-3 leading-tight">
              Three steps to <span className="text-gradient">your circle</span>.
            </h2>
          </div>

          <div className="grid md:grid-cols-3 gap-6 lg:gap-8">
            {steps.map((s, i) => (
              <motion.div
                key={s.title}
                initial={{ opacity: 0, y: 30 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.15 }}
                className="relative p-8 rounded-3xl bg-card border border-border shadow-soft hover:shadow-glow transition-shadow"
              >
                <div className="absolute -top-4 -right-4 w-12 h-12 rounded-2xl bg-gradient-warm flex items-center justify-center text-primary-foreground font-display text-xl shadow-glow">
                  {i + 1}
                </div>
                <s.icon className="w-10 h-10 text-primary mb-6" strokeWidth={1.5} />
                <h3 className="font-display text-2xl mb-3">{s.title}</h3>
                <p className="text-muted-foreground leading-relaxed">{s.text}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* TESTIMONIALS */}
      <section className="py-24 md:py-32 max-w-7xl mx-auto px-6">
        <div className="text-center mb-16">
          <span className="text-sm font-semibold text-primary uppercase tracking-wider">Real stories</span>
          <h2 className="font-display text-4xl md:text-6xl mt-3 max-w-3xl mx-auto leading-tight">
            People who <span className="text-gradient">found their crew</span>.
          </h2>
        </div>

        <div className="grid md:grid-cols-3 gap-6">
          {testimonials.map((t, i) => (
            <motion.figure
              key={t.name}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ delay: i * 0.12 }}
              className="p-8 rounded-3xl bg-card border border-border shadow-soft"
            >
              <div className="text-primary mb-4 flex gap-0.5">
                {[...Array(5)].map((_, j) => <Star key={j} className="w-4 h-4 fill-current" />)}
              </div>
              <blockquote className="text-lg leading-relaxed mb-6">"{t.quote}"</blockquote>
              <figcaption className="flex items-center gap-3">
                <img src={t.img} alt="" width={512} height={512} loading="lazy" className="w-12 h-12 rounded-full object-cover" />
                <div>
                  <div className="font-semibold">{t.name}</div>
                  <div className="text-sm text-muted-foreground">{t.role}</div>
                </div>
              </figcaption>
            </motion.figure>
          ))}
        </div>
      </section>

      {/* SAFETY */}
      <section className="py-24 max-w-7xl mx-auto px-6">
        <motion.div
          initial={{ opacity: 0, scale: 0.97 }}
          whileInView={{ opacity: 1, scale: 1 }}
          viewport={{ once: true }}
          className="relative overflow-hidden rounded-[2rem] bg-gradient-hero p-10 md:p-16 text-primary-foreground"
        >
          <div className="absolute -top-20 -right-20 w-96 h-96 rounded-full bg-white/10 blur-3xl" />
          <div className="relative grid md:grid-cols-2 gap-10 items-center">
            <div>
              <Shield className="w-12 h-12 mb-6" strokeWidth={1.5} />
              <h2 className="font-display text-4xl md:text-5xl mb-4 leading-tight">
                A community you can actually trust.
              </h2>
              <p className="text-primary-foreground/85 text-lg leading-relaxed">
                Every member is ID-verified. Every host is trained. Every event is moderated. Kindness isn't a hope here — it's the rule.
              </p>
            </div>
            <div className="grid grid-cols-2 gap-4">
              {[
                { n: "100%", l: "ID-verified members" },
                { n: "24/7", l: "Trust & safety team" },
                { n: "0", l: "Tolerance for harassment" },
                { n: "Real", l: "Profiles only" },
              ].map((s) => (
                <div key={s.l} className="bg-white/10 backdrop-blur rounded-2xl p-5 border border-white/20">
                  <div className="font-display text-3xl mb-1">{s.n}</div>
                  <div className="text-sm text-primary-foreground/80">{s.l}</div>
                </div>
              ))}
            </div>
          </div>
        </motion.div>
      </section>

      {/* FINAL CTA */}
      <section className="py-24 md:py-32 text-center max-w-3xl mx-auto px-6">
        <motion.h2
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="font-display text-5xl md:text-7xl leading-[1] mb-6"
        >
          Your people are <span className="text-gradient">already here</span>.
        </motion.h2>
        <p className="text-lg text-muted-foreground mb-10">
          First month free. Cancel anytime. Real friendships take time — we'll help with the first part.
        </p>
        <motion.button
          whileHover={{ scale: 1.04 }}
          whileTap={{ scale: 0.97 }}
          className="inline-flex items-center gap-2 px-9 py-5 rounded-full bg-foreground text-background font-semibold text-lg shadow-glow"
        >
          Find my circle <ArrowRight className="w-5 h-5" />
        </motion.button>
      </section>

      <Footer />
    </div>
  );
}
