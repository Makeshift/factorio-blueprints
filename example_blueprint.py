"""
Example script demonstrating factorio-draftsman usage.
This example creates a simple blueprint with constant combinators,
display panels, and a circuit-controlled lamp.

Based on the example from the redruin1/factorio-draftsman repository.
"""

from draftsman.blueprintable import Blueprint
from draftsman.constants import Direction
from draftsman.entity import ConstantCombinator, DisplayPanel, DeciderCombinator, Lamp
from draftsman.signatures import SignalID


def create_example_blueprint():
    """Create a simple example blueprint with entities and circuit connections."""
    # Create new Blueprint instance
    blueprint = Blueprint()  # type: ignore[call-arg]
    blueprint.label = "Example Blueprint"
    blueprint.description = "A simple blueprint demonstrating draftsman capabilities."
    blueprint.version = (2, 0)  # For Factorio version 2.0

    # Add constant combinators spelling out "hello"
    test_string = "hello"
    for i, char in enumerate(test_string):
        signal_string = f"signal-{char.upper()}"
        
        # Create constant combinator
        constant_combinator = ConstantCombinator(
            "constant-combinator",
            tile_position=(i - 2, 0)  # type: ignore[arg-type]
        )
        section = constant_combinator.add_section()
        section.set_signal(index=0, name=signal_string, count=0)
        blueprint.entities.append(constant_combinator)
        
        # Create display panel
        display_panel = DisplayPanel(
            "display-panel",
            tile_position=(i - 2, 1),  # type: ignore[arg-type]
            icon=signal_string,
            always_show_in_alt_mode=True
        )
        blueprint.entities.append(display_panel)

    # Add a simple blinking lamp circuit
    # Constant combinator that outputs signal-red with value 1
    blueprint.entities.append(
        "constant-combinator",
        id="constant",
        tile_position=(-1, 3),
        direction=Direction.EAST
    )
    
    # Decider combinator for clock logic
    blueprint.entities.append(
        "decider-combinator",
        id="clock",
        tile_position=(0, 3),
        direction=Direction.EAST
    )
    
    # Small lamp that blinks
    blueprint.entities.append(
        "small-lamp",
        id="blinker",
        tile_position=(2, 3)
    )

    # Configure the constant combinator
    constant: ConstantCombinator = blueprint.entities["constant"]  # type: ignore
    constant.add_section().set_signal(index=0, name="signal-red", count=1)

    # Configure the decider combinator as a clock
    clock: DeciderCombinator = blueprint.entities["clock"]  # type: ignore
    clock.conditions = [
        DeciderCombinator.Condition(
            first_signal="signal-red",
            comparator="<=",
            constant=60
        )
    ]
    clock.outputs = [DeciderCombinator.Output(signal="signal-red")]

    # Configure the lamp
    blinker: Lamp = blueprint.entities["blinker"]  # type: ignore
    blinker.circuit_enabled = True
    blinker.set_circuit_condition(SignalID(name="signal-red", type="virtual"), "=", 60)
    blinker.use_colors = True

    # Create circuit connections
    blueprint.add_circuit_connection(
        color="green",
        entity_1="constant",
        entity_2="clock"
    )
    blueprint.add_circuit_connection(
        color="red",
        entity_1="clock",
        side_1="input",
        entity_2="clock",
        side_2="output"
    )
    blueprint.add_circuit_connection(
        color="green",
        entity_1="clock",
        side_1="output",
        entity_2="blinker",
        side_2="input"
    )

    return blueprint


def main():
    """Main function to create and display the blueprint."""
    print("Creating example Factorio blueprint using draftsman...")
    
    # Create the blueprint
    blueprint = create_example_blueprint()
    
    # Print blueprint information
    print(f"Blueprint Label: {blueprint.label}")
    print(f"Description: {blueprint.description}")
    print(f"Number of entities: {len(blueprint.entities)}")
    
    # Export to string
    blueprint_string = blueprint.to_string()
    print(f"\nBlueprint string (first 100 characters):")
    print(blueprint_string[:100] + "...")
    
    # You can also export to a file
    with open("example_blueprint.txt", "w") as f:
        f.write(blueprint_string)
    print("\nBlueprint exported to 'example_blueprint.txt'")
    
    print("\nExample completed successfully!")
    print("You can import this blueprint string into Factorio.")


if __name__ == "__main__":
    main()
