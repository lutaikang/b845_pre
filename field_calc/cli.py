import argparse
import sys
import json
import os
from typing import List
from .core import PointCharge, calculate_field_at_point, calculate_potential_at_point, electric_flux, electric_field

CHARGES_FILE = ".field_calc_charges.json"


def load_charges() -> List[PointCharge]:
    if not os.path.exists(CHARGES_FILE):
        return []
    try:
        with open(CHARGES_FILE, 'r') as f:
            data = json.load(f)
            return [PointCharge(**c) for c in data]
    except json.JSONDecodeError:
        return []


def save_charges(charges: List[PointCharge]):
    with open(CHARGES_FILE, 'w') as f:
        data = [{'q': c.q, 'x': c.x, 'y': c.y, 'z': c.z} for c in charges]
        json.dump(data, f, indent=2)


def cmd_add(args):
    charges = load_charges()
    charges.append(PointCharge(q=args.q, x=args.x, y=args.y, z=args.z))
    save_charges(charges)
    print(f"Added charge q={args.q} at ({args.x}, {args.y}, {args.z})")


def cmd_drop(args):
    charges = load_charges()
    if 0 <= args.index < len(charges):
        removed = charges.pop(args.index)
        save_charges(charges)
        print(
            f"Removed charge {args.index}: q={removed.q} at ({removed.x}, {removed.y}, {removed.z})")
    else:
        print(f"Error: Invalid index {args.index}")


def cmd_list(args):
    charges = load_charges()
    if not charges:
        print("No charges added.")
        return
    print("Current charges:")
    for i, c in enumerate(charges):
        print(f"  [{i}] q={c.q: .3e}, pos=({c.x}, {c.y}, {c.z})")


def cmd_clear(args):
    if os.path.exists(CHARGES_FILE):
        os.remove(CHARGES_FILE)
    print("All charges cleared.")


def cmd_calc(args):
    charges = load_charges()
    if not charges:
        print("No charges to calculate field from.")
        return

    (Ex, Ey, Ez), E_mag = calculate_field_at_point(
        charges, args.x, args.y, args.z)
    V = calculate_potential_at_point(charges, args.x, args.y, args.z)

    print(f"Point: ({args.x}, {args.y}, {args.z})")
    print(f"Electric Field Vector: ({Ex:.3e}, {Ey:.3e}, {Ez:.3e}) N/C")
    print(f"Electric Field Magnitude: {E_mag:.3e} N/C")
    print(f"Electric Potential: {V:.3e} V")


def main():
    parser = argparse.ArgumentParser(description="Electric Field Calculator")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Add command
    parser_add = subparsers.add_parser("add", help="Add a point charge")
    parser_add.add_argument("q", type=float, help="Charge in Coulombs")
    parser_add.add_argument("x", type=float, help="x coordinate")
    parser_add.add_argument("y", type=float, help="y coordinate")
    parser_add.add_argument("z", type=float, help="z coordinate")

    # Drop command
    parser_drop = subparsers.add_parser("drop", help="Drop a charge by index")
    parser_drop.add_argument(
        "index", type=int, help="Index of charge to remove")

    # List command
    subparsers.add_parser("list", help="List all charges")

    # Clear command
    subparsers.add_parser("clear", help="Clear all charges")

    # Calculate command
    parser_calc = subparsers.add_parser(
        "calc", help="Calculate field and potential at a point")
    parser_calc.add_argument("x", type=float, help="x coordinate")
    parser_calc.add_argument("y", type=float, help="y coordinate")
    parser_calc.add_argument("z", type=float, help="z coordinate")

    # Legacy support check
    # Check if first arg is not one of the new commands and might be a number
    if len(sys.argv) > 1 and sys.argv[1] not in ['add', 'drop', 'list', 'clear', 'calc', '-h', '--help']:
        try:
            q = float(sys.argv[1])
            r_arg = sys.argv[2] if len(sys.argv) == 3 else 'r'
            # Simple heuristic: if it parses as float, treat as legacy
            print("Running in legacy mode...")
            electric_flux(q)
            if r_arg == 'r':
                electric_field(q, 'r')
            else:
                try:
                    r_val = float(r_arg)
                    electric_field(q, r_val)
                except ValueError:
                    print("Error: radius must be a number or 'r'")
                    sys.exit(1)
            return
        except ValueError:
            pass

    args = parser.parse_args()

    if args.command == "add":
        cmd_add(args)
    elif args.command == "drop":
        cmd_drop(args)
    elif args.command == "list":
        cmd_list(args)
    elif args.command == "clear":
        cmd_clear(args)
    elif args.command == "calc":
        cmd_calc(args)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
