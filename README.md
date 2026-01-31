# Electric Field Calculator

A tool to calculate electric flux, field, and potential from point charges.

## Installation

```bash
pip install -e .
```

## Usage

### Legacy Mode (Single Charge)

Calculate flux and field magnitude for a single point charge at the origin.

```bash
field-calc <charge_in_C> [radius_in_m|"r"]
```

Example:
```bash
field-calc 1e-6 0.1
```

### Multi-Charge Mode (Cartesian Coordinates)

You can add multiple charges to a workspace and calculate the total electric field vector and potential at any point.

1. **Add charges**:
   ```bash
   field-calc add <q> <x> <y> <z>
   ```
   Example: Add a +1nC charge at (1, 0, 0)
   ```bash
   field-calc add 1e-9 1 0 0
   ```

2. **List charges**:
   ```bash
   field-calc list
   ```

3. **Calculate Field and Potential**:
   Calculate at a target point (x, y, z).
   ```bash
   field-calc calc <x> <y> <z>
   ```
   Example: Calculate at origin (0, 0, 0)
   ```bash
   field-calc calc 0 0 0
   ```

4. **Drop a charge**:
   Remove a charge by its index (found via `list`).
   ```bash
   field-calc drop <index>
   ```

5. **Clear all charges**:
   ```bash
   field-calc clear
   ```
