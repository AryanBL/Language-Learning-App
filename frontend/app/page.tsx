import Link from "next/link";

export default function Home() {
  return <section className="hero"><div className="eyebrow">LANGUAGE LEARNING · SPRINT 01</div><h1>Every language begins with a conversation.</h1><p>Create your learner account and take the first step toward a more personal way to learn.</p><div className="actions"><Link className="button" href="/register">Start learning <span aria-hidden="true">→</span></Link><Link className="button secondary" href="/login">I have an account</Link></div><div className="hero-card"><span className="spark">✦</span><div><strong>A thoughtful beginning</strong><p>Verify your email, sign in securely, and get ready for the next chapter.</p></div></div></section>;
}

