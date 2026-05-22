import { createFileRoute } from "@tanstack/react-router";
import { motion } from "motion/react";
import { Mail, MessageCircle, MapPin } from "lucide-react";
import { Navbar } from "@/components/Navbar";
import { Footer } from "@/components/Footer";

export const Route = createFileRoute("/contact")({
  head: () => ({
    meta: [
      { title: "Contact — Kindred" },
      { name: "description", content: "Get in touch with the Kindred team. We reply within one business day." },
      { property: "og:title", content: "Contact — Kindred" },
      { property: "og:description", content: "Reach the Kindred team." },
    ],
  }),
  component: ContactPage,
});

function ContactPage() {
  return (
    <div className="min-h-screen bg-background">
      <Navbar />
      <section className="pt-36 pb-16 px-6 max-w-5xl mx-auto">
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}>
          <span className="text-sm font-semibold text-primary uppercase tracking-wider">Say hello</span>
          <h1 className="font-display text-5xl md:text-7xl mt-3 leading-[1]">
            Let's <span className="text-gradient">talk</span>.
          </h1>
          <p className="text-lg text-muted-foreground mt-5 max-w-xl">
            Questions, press, partnerships — we read everything within a business day.
          </p>
        </motion.div>
      </section>

      <section className="max-w-5xl mx-auto px-6 pb-24 grid md:grid-cols-2 gap-10">
        <motion.form initial={{ opacity: 0, y: 20 }} whileInView={{ opacity: 1, y: 0 }} viewport={{ once: true }} className="space-y-5 bg-card p-8 rounded-3xl border border-border shadow-soft">
          <div>
            <label className="text-sm font-semibold mb-2 block">Name</label>
            <input className="w-full px-4 py-3 rounded-xl bg-background border border-border focus:border-primary outline-none" placeholder="Your name" />
          </div>
          <div>
            <label className="text-sm font-semibold mb-2 block">Email</label>
            <input type="email" className="w-full px-4 py-3 rounded-xl bg-background border border-border focus:border-primary outline-none" placeholder="you@email.com" />
          </div>
          <div>
            <label className="text-sm font-semibold mb-2 block">Message</label>
            <textarea rows={5} className="w-full px-4 py-3 rounded-xl bg-background border border-border focus:border-primary outline-none resize-none" placeholder="Tell us what's on your mind" />
          </div>
          <button type="button" className="w-full py-3.5 rounded-full bg-foreground text-background font-semibold hover:scale-[1.02] transition-transform">
            Send message
          </button>
        </motion.form>

        <div className="space-y-5">
          {[
            { icon: Mail, title: "Email us", text: "hello@kindred.app" },
            { icon: MessageCircle, title: "Member support", text: "support@kindred.app" },
            { icon: MapPin, title: "HQ", text: "Brooklyn, New York" },
          ].map((c) => (
            <div key={c.title} className="p-6 bg-card rounded-2xl border border-border flex items-start gap-4">
              <div className="w-12 h-12 rounded-xl bg-gradient-warm flex items-center justify-center text-primary-foreground shrink-0">
                <c.icon className="w-5 h-5" />
              </div>
              <div>
                <div className="font-semibold">{c.title}</div>
                <div className="text-muted-foreground">{c.text}</div>
              </div>
            </div>
          ))}
        </div>
      </section>
      <Footer />
    </div>
  );
}
