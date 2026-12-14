import React from "react";
import { C, FONT_BODY } from "../theme";
import { useLayout } from "./Stage";

/** How far captions move up to leave room for the footer line. */
export const FOOTER_LIFT = 30;

/**
 * A short disclosure that stays at the bottom of every scene, under the
 * captions. Small, but sized to stay readable on a phone.
 */
export const FooterDisclosure: React.FC<{ text: string; tone?: "dark" | "light" }> = ({ text, tone = "dark" }) => {
  const L = useLayout();
  return (
    <div
      style={{
        position: "absolute",
        left: 0,
        right: 0,
        bottom: L.tall ? 18 : 12,
        padding: "0 22px",
        fontFamily: FONT_BODY,
        fontWeight: 500,
        fontSize: L.tall ? 20 : 19,
        lineHeight: 1.25,
        textAlign: "center",
        // light tone is for scenes whose bottom edge is dark (the logo card)
        color: tone === "light" ? C.paper : C.inkSoft,
      }}
    >
      {text}
    </div>
  );
};
