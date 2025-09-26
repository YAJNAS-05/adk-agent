# manual_test.py - Test without API calls
import json

def manual_test():
    """Test the JSON structure without actual translation."""
    
    # Create test input
    test_data = {
        "target_language": "Spanish",
        "text": "Hello world"
    }
    
    with open("test_input.json", "w") as f:
        json.dump(test_data, f, indent=2)
    
    print("✓ Created test_input.json")
    print("📄 Contents:")
    print(json.dumps(test_data, indent=2))
    
    # Show expected output format
    expected_output = {"translated_text": "Hola mundo"}
    print("\n📤 Expected output format:")
    print(json.dumps(expected_output, indent=2))

if __name__ == "__main__":
    manual_test()