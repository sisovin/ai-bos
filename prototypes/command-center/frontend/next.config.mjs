/** PROTOTYPE (M0-CGO-001). Local only. */
const api = process.env.NEXT_PUBLIC_API_BASE ?? "http://localhost:8000";
export default {
  poweredByHeader: false,
  async headers() {
    return [{
      source: "/:path*",
      headers: [
        { key: "Content-Security-Policy", value: [
          "default-src 'self'",
          `connect-src 'self' ${api}`,
          "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
          "font-src https://fonts.gstatic.com",
          "script-src 'self' 'unsafe-inline'" + (process.env.NODE_ENV === "development" ? " 'unsafe-eval'" : ""),
          "img-src 'self' data:",
          "frame-ancestors 'none'",
        ].join("; ") },
        { key: "X-Content-Type-Options", value: "nosniff" },
        { key: "Referrer-Policy", value: "no-referrer" },
      ],
    }];
  },
};
