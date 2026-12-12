This file holds the rules for judging a listing. They are shared by the search agents and the main agent (who judges each listing), so they exist in one place only.

# Qualification rules

All of these must hold:

- It is the complete item, not a loose part, spare part or component (for example a loose lamp shade, a chair frame without seat, a poster frame without the poster).
- It is not described as defective, broken or for repair.
- It is not reserved.
- It is the target model, or a defensible match to the target designer/manufacturer.
- It is the kind of item in `Type` when one is given. `Type` is derived by Claude, not set by the user, so treat it as a guide: a listing of another kind that clearly fits model or designer and `Krav til varen` is still a match.
- Title and description contain none of the rejected words (ignore case and obvious inflections).
- It meets the row's `Krav til varen` (free text from the user), and is none of the things it rules out. Read it as the user means it: colour, size, material, edition, condition or anything else. If the listing does not show whether a requirement is met, the candidate can still be reported, with the open point in `Forbehold`. If the field is empty or says "ingen", there are no extra requirements.
- Price is not above the maximum price. Do not convert currencies unless the listing's currency and a conversion source are clear.

**Reference image as a filter.** If a target row has reference images (`images`), the photo in the listing must show the same kind of product as the reference. The product must be the same; colour, lighting, angle, background and photo quality may differ and are not a reason to reject. Ask: does this photo show the product I am looking for? If the listing has no usable photo, or the photo shows a clearly different product (other model, other type, or a loose part), the candidate is not reported. If the photo is inconclusive, report it as `Uklar identitet` with `Forbehold: foto ikke entydigt`.

Judge identity from title, description, seller details and images together. Give each candidate one status:

- **Bekræftet:** model and type are supported by the listing's own evidence.
- **Sandsynlig med forbehold:** most evidence fits, but a small discrepancy or missing detail remains. State it in `Forbehold`.
- **Uklar identitet:** you cannot tell if it is the right item.

If it is clearly not a match (wrong model, type, condition, price, rejected word, or it clearly fails `Krav til varen`), do not report it.

Do not infer authenticity from appearance. Do not call an item authentic unless the listing establishes it.
