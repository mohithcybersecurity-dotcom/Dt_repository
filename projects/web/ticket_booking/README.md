# Ticket Booking Form

A single-page HTML form for booking bus, train, or flight tickets. It collects name, email, mobile number, travel type, route, date, time, number of tickets, class, and payment method.

## Files

- `index.html`: the page, with CSS included in the `<style>` block.

## How to run

Open `index.html` in any web browser.

## Skills used

HTML forms, input types, radio buttons, dropdown menus, and basic CSS styling.

## Known issues

- The form has no action, so clicking "Book Ticket" does not save or send anything.
- The number-of-tickets field uses `type="num"`, which is not a valid input type. It should be `type="number"`.
- The CSS `padding:px;` is invalid and is ignored by the browser.
- The checkbox for terms and conditions is not linked to a label.
