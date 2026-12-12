# Advanced SQL & Data Science Lab

A hands-on technical portfolio focused on Advanced SQL,
Python, Product Analytics, Growth Analytics, Statistics
and Applied Data Science.

This repository demonstrates the development of analytical
solutions to realistic commercial and product challenges,
from relational database design and data validation to
customer behaviour analysis and statistical modelling.

## Project Objectives

- Develop advanced SQL and Python capabilities.
- Build reproducible analytical workflows.
- Solve realistic product and commercial business problems.
- Apply statistical methods to business decision-making.
- Develop end-to-end data science solutions.
- Demonstrate technical accuracy and analytical reasoning.

## Technology Stack

- PostgreSQL
- SQL
- Python 3.11
- Pandas
- Git and GitHub
- Visual Studio Code

## Featured Project: TravelGrowth

TravelGrowth is a fictional online travel marketplace
designed to simulate realistic customer journeys,
product engagement, bookings and payment behaviour.

The project uses synthetic data to build a scalable
analytical database supporting product, growth and
commercial analytics.

### Database Architecture

The PostgreSQL database uses the `travelgrowth` schema
and contains five relational tables.

```mermaid
erDiagram
    USERS |o--o{ SESSIONS : generates
    SESSIONS ||--o{ EVENTS : contains
    SESSIONS ||--o{ BOOKINGS : generates
    BOOKINGS ||--o{ PAYMENTS : receives
```

| Table | Data Grain |
|---|---|
| Users | One row per registered user |
| Sessions | One row per website session |
| Events | One row per product event |
| Bookings | One row per booking |
| Payments | One row per payment attempt |

The database supports anonymous sessions, repeat visits,
multiple product events, multiple bookings and payment
retries.

### Dataset Scale and Progress

| Dataset | Target Records | Current Status |
|---|---:|---|
| Users | 100,000 | Generated, validated and loaded |
| Sessions | 500,000 | Generated; final validation pending |
| Events | 3,000,000 | Planned |
| Bookings | 50,000 | Planned |
| Payments | Behaviour-dependent | Planned |

### Data Quality and Validation

Implemented data quality practices include:

- Primary and foreign key constraints
- Booking and payment validation constraints
- Unique identifier validation
- Missing value validation
- Referential integrity checks
- Many-to-one merge validation
- Chronological consistency checks
- UTC timestamp standardisation
- Reproducible synthetic data generation using random seeds

Generated CSV datasets are excluded from version control.
The repository retains the scripts used to generate them.

### Planned Analytical Applications

- Customer acquisition and channel performance
- Product conversion funnels
- Customer retention and cohort analysis
- Customer segmentation
- Gross booking value and commission revenue
- Payment failures and retry recovery
- Experimentation and A/B testing
- Predictive modelling

## Repository Structure

```text
advanced-sql-ds-lab/
├── sql/
│   ├── 01_foundations/
│   ├── 02_joins/
│   ├── 03_customer_journeys/
│   ├── 04_product_analytics/
│   ├── 05_financial_analytics/
│   └── 06_travelgrowth/
├── python/
│   └── travelgrowth/
├── .gitignore
└── README.md
```

## Technical Concepts Explored

### SQL

- Joins and relational data modelling
- Common table expressions
- Subqueries
- Conditional aggregation
- Window functions
- Ranking and running totals
- Financial and time series analytics
- Calendar scaffolding
- Rolling averages
- Database constraints

### Python and Pandas

- DataFrame manipulation
- Filtering and aggregation
- DataFrame merging
- Missing value handling
- Synthetic data generation
- Weighted random sampling
- Date and timestamp manipulation
- Data quality validation

## Project Roadmap

- [x] SQL foundations and relational analytics
- [x] Window function exercises
- [x] Python and Pandas foundations
- [x] TravelGrowth database architecture
- [x] Database validation constraints
- [x] User dataset generation and loading
- [x] Session dataset final validation and loading
- [ ] Product event generation
- [ ] Booking and payment generation
- [ ] Advanced product and growth analytics
- [ ] SQL performance optimisation
- [ ] Statistics and experimentation
- [ ] Machine learning and predictive modelling
- [ ] End-to-end analytical case studies

## Project Status

Active development.

This repository is continuously evolving through practical
implementation, technical exercises, data validation and
business-focused analytical investigations.

All TravelGrowth data is synthetic. Simulated distributions
and relationships should not be interpreted as real-world
industry benchmarks.

## Author

Victor Babalola

Analytics | SQL | Python | Data Science | AI Evaluation

[GitHub Profile](https://github.com/wikigist)