# Day 2: Domain-Driven Design Foundations

Thursday, Nov 19, 2026.
Goal for the day: "I can model a business domain."

## Modules (from the course overview)

1. Why DDD matters even more in the AI era
2. Core DDD concepts
3. Strategic design
4. Modeling domain behavior

Hands-on lab: use AI to discover and model the domain.

## Material in this folder

| Path | What it is |
|---|---|
| `DDD_Overview.md` | The DDD overview: strategic design (domain, bounded contexts, context map and event map), then tactical design inside one bounded context (Matching). |
| `AI Assisted Development BootCamp Class 2 - Slides 1-19.pdf` / `.pptx` | Slides 1 to 19 of the Class 2 deck, captured as full-screen images (the text cannot be edited). |
| `00_Case_Study/Copy of Annex-A-Detailed-Software-Requirements-Specification-SRS.pdf` | The case study: the SRS for an AI-Driven Job Matching Platform (job seekers, employers, job posting, recommendation engines, integrations, reporting, notifications). Requirements are numbered `FR-xx`. |
| `01_Identify_Domains/Domains.xlsx` | Hands-On 1 results, one sheet per team: the SRS split into core, supporting and generic subdomains. |
| `02_Ubiquitous_Language/Ubiquitous Language.xlsx` | One sheet per team: a glossary of domain terms from the SRS, with each term's meaning and its source requirement. |

## What was learned

### Why DDD (slides 3 to 10)

- **The problem:** business complexity grows, business people and developers talk past each other, and systems become hard to maintain.
  Traditional approaches focus too much on technical architecture and have no shared language.
- **What DDD is:** an approach that ties the business domain closely to the software model.
  It tackles complexity by aligning the code with the domain through modeling and collaboration.
- **Focus on the core domain:** the core domain is where the competitive advantage lies.
  Keep its logic apart from generic and infrastructure concerns.
- **Benefits:** modular, loosely coupled and testable code, a shared understanding through Ubiquitous Language, and more effective teams.
- **When to use it:** complex domains whose rules change.
  It is overkill for simple CRUD, throwaway projects, or teams with no access to domain experts.
  It is not a silver bullet.
- **Misconceptions:** DDD is not only for big companies and is not overengineering.
  It is about managing complexity, and the tactical patterns are tools, not the goal.
- **History:** Fowler's Domain Model pattern (2002) and Eric Evans' "Blue Book" (2003).
  Then came CQRS and Event Sourcing (around 2010), Vernon's "Red Book" and Brandolini's EventStorming (2013), bounded contexts as microservice boundaries (2014 to 2015), and Khononov's "Learning DDD" (2021).

### Key terms (slide 11)

| Term | Meaning |
|---|---|
| Domain | The sphere of knowledge and activity around which the application logic revolves. |
| Model | A system of abstractions that describes selected aspects of a domain. |
| Ubiquitous Language | The shared language used by developers and domain experts. |
| Entity | An object with a distinct identity that runs through time. |
| Value Object | An object that describes characteristics without identity. |
| Aggregate | A cluster of domain objects treated as a single unit. |
| Repository | The mechanism to access aggregates. |
| Bounded Context | An explicit boundary where a particular model is defined and applicable. |

**Strategic vs tactical design (slide 12):** strategic design decides *where* things go (boundaries, team alignment, integration).
Tactical design decides *how* things are built inside a bounded context (entities, aggregates, repositories).

### Strategic design (slides 13 to 19)

- **Goals:** autonomy, consistency, clarity.
- **Domain types:**
  - **Core domain:** the strategic heart of the business.
  - **Supporting subdomain:** helps the core but is not unique.
  - **Generic subdomain:** common functionality such as payments and logging.
  - Example from an online learning platform: Course Management is core, Instructor Scheduling is supporting, and Authentication & Billing is generic.
- **Hands-On 1, Identify Domains:** teams classified the Job Matching SRS (see `01_Identify_Domains/Domains.xlsx`).
  Typical result: AI Job Matching & Recommendation is core; Job Management, Profiles, Taxonomy and Integration are supporting; and Identity & Access, Notification, Reporting and Content Management are generic.
  Teams used AI to discuss and agree on their domain lists.
- **Ubiquitous Language:** one shared language between developers and domain experts, used in code, docs, tests and conversations.
  It evolves over time.
  Code should use the domain's words:

  | Domain term | Misaligned code | Refactored |
  |---|---|---|
  | "Cart" | `TempOrder` | `ShoppingCart` |
  | "Checkout" | `SubmitCart()` | `CheckoutCart()` |
  | "Customer" | `UserProfile` | `Customer` |
  | "Add Item to Cart" | `InsertLineItem(int id)` | `AddProductToCart(ProductId)` |
  | "Place Order" | `ConfirmPurchase()` | `PlaceOrder()` |

  Teams then built a Ubiquitous Language glossary for the Job Matching platform (see `02_Ubiquitous_Language/Ubiquitous Language.xlsx`).

## Teaching order for the next batch

1. Why DDD, its benefits, and when to use it or not (slides 3 to 10).
2. The key terms, and strategic vs tactical design (slides 11 and 12).
3. Domain types, then Hands-On 1: give teams the SRS and have them identify the core, supporting and generic subdomains with AI's help.
4. Ubiquitous Language, then have teams build a glossary from the SRS.
5. The DDD overview (`DDD_Overview.md`): strategic design from domain to event map, then tactical design inside one bounded context.

Not captured yet: the deck beyond slide 19, which covers the rest of strategic design and modeling domain behavior.
