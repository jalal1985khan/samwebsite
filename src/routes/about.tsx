import { createFileRoute } from "@tanstack/react-router";
import { motion } from "motion/react";
import { Navbar } from "@/components/Navbar";
import { Footer } from "@/components/Footer";
import hero from "@/assets/hero-friends.jpg";

export const Route = createFileRoute("/about")({
  head: () => ({
    meta: [
      { title: "About — Kindred" },
      { name: "description", content: "Kindred is a community for grown-ups making real friends, built around shared interests." },
      { property: "og:title", content: "About — Kindred" },
      { property: "og:description", content: "Why we built a friendship community for adults." },
    ],
  }),
  component: AboutPage,
});

function AboutPage() {
  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      <section className="pt-36 pb-16 px-6 max-w-5xl mx-auto">
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}>
          <span className="text-sm font-semibold text-primary uppercase tracking-wider">Our story</span>
          <h1 className="font-display text-5xl md:text-7xl mt-3 leading-[1] max-w-3xl">
            Friendship deserves <span className="text-gradient">better tools</span>.
          </h1>
        </motion.div>
      </section>

      <section className="max-w-5xl mx-auto px-6 pb-16">
        <motion.div initial={{ opacity: 0, scale: 0.97 }} whileInView={{ opacity: 1, scale: 1 }} viewport={{ once: true }} className="aspect-[16/9] rounded-[2rem] overflow-hidden shadow-glow">
          <img src={hero} alt="Friends" className="w-full h-full object-cover" />
        </motion.div>
      </section>

      <section className="max-w-3xl mx-auto px-6 pb-24 space-y-8 text-lg leading-relaxed text-muted-foreground">
        <p>Making friends as an adult is hard. Apps are noisy, bars are loud, and "let's grab coffee soon" rarely turns into anything real. Kindred started because we wanted somewhere different.</p>
        <p>We build small circles — six to ten people, grouped by city, life stage, and the things they actually like doing. Then we make sure something is happening every week. Hikes. Supper clubs. Game nights. Quiet book afternoons.</p>
        <p className="text-foreground font-semibold">No swiping. No pressure. Just regular people, showing up.</p>
      </section>
      <Footer />
    </div>
  );
}
