# Retrofitting Types and Tests

## 1. Project Overview

The project started as a deliberately untyped and untested Python inventory utility.

The objective was to improve maintainability by introducing type annotations and comprehensive pytest tests while preserving existing behaviour.

**Technology stack:**
- Python 3.13.18
- Pyright 1.1.414
- pytest 9.2.0
- pytest-cov 7.1.0
- TypedDict

## 2. Baseline Assessment

Before making changes, the original codebase was audited.

| Metric | Baseline |
|---|---:|
| Public functions | 6 |
| Functions with type annotations | 0 |
| Tests collected | 0 |
| Executable statements | 24 |
| Covered statements | 0 |
| Statement coverage | 0% |
| Pyright errors | 0 |

Pyright initially reported zero diagnostics. However, all six public functions were untyped. This demonstrated that zero Pyright errors did not imply complete type coverage.

Pytest collected no tests, and coverage reported that no data was collected.

## 3. Type Annotation Improvements

All six public functions were annotated:

1. `find_item()` — accepts a list of InventoryItem records and returns an InventoryItem or None.
2. `total_value()` — returns the calculated inventory value as a float.
3. `available_items()` — returns a list of available inventory records.
4. `apply_discount()` — accepts numeric price and percentage arguments and returns a float.
5. `adjust_quantity()` — returns the updated InventoryItem and preserves existing exception behaviour.
6. `inventory_summary()` — returns a dictionary containing integer and floating-point summary values.

A `TypedDict` named `InventoryItem` was introduced to define the expected inventory record structure:

- sku: str
- price: float
- quantity: int

Minimal docstrings were added to public functions.

## 4. Testing Strategy

A reusable pytest fixture, `sample_inventory`, provides three inventory records for testing.

The test suite covers:

- Existing and missing SKU lookups.
- Inventory value calculations.
- Empty inventory.
- Available and unavailable inventory items.
- Discount calculations and rounding.
- Discount boundary conditions (0% and 100%).
- Invalid discount percentages.
- Quantity increases and decreases.
- Negative resulting quantities.
- Missing SKU exceptions.
- Inventory summary calculations.

Parameterized tests were used for discount calculations and invalid discount percentages.

Mutation behaviour was verified by checking the original inventory records after quantity adjustments.

## 5. Before-and-After Results

| Metric | Before | After |
|---|---:|---:|
| Typed public functions | 0/6 | 6/6 |
| Tests collected | 0 | 19 |
| Executable statements | 24 | 29 |
| Statements missed | 24 | 0 |
| Statement coverage | 0% | 100% |
| Pyright diagnostics | 0 | 0 |

Final verification commands:

```bash
python -m pytest --cov=src --cov-report=term-missing
pyright src/ tests/
```

Results:
- 19 tests passed.
- 100% statement coverage.
- 0 missed statements.
- 0 Pyright errors, warnings or informational diagnostics.

### Additional verification

Pyright was also configured in strict mode using pyrightconfig.json.

Result:
- Strict type checking: Passed.
- Errors: 0.

## 6. Behaviour Preservation

The original business logic was retained.

Important behaviours verified include:

- Missing item lookups return None.
- Missing SKUs during quantity adjustment raise KeyError.
- Negative resulting quantities raise ValueError.
- Failed quantity adjustments do not modify inventory.
- Successful quantity adjustments mutate the original inventory record.
- Discounts outside the 0–100 range raise ValueError.

## 7. AI Assistance

AI was used as a development assistant to:

- Analyse the original untyped implementation.
- Recommend an order for introducing annotations and tests.
- Explain TypedDict, union types and return contracts.
- Suggest pytest fixtures and parameterized tests.
- Identify meaningful edge cases.
- Review source code and test quality.

All suggested changes were reviewed and executed locally. Pyright and pytest were used to independently validate the resulting code.

## 8. Limitations and Future Improvements

- Pyright was run using its default checking configuration; stricter type-checking settings could be introduced in a future iteration.
- The current inventory representation remains dictionary-based.
- Runtime validation of external inventory data is outside the scope of this exercise.
- Additional tests could explore unusual numeric inputs and floating-point precision.

## 9. Conclusion

The project demonstrates how type annotations and automated tests can be introduced together to improve an existing Python codebase.

The final implementation has six typed public functions, 19 passing tests and 100% statement coverage, with the original business behaviour preserved.