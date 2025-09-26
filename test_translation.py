# test_translation.py
from tools.translation_tool import TranslationTool
import json
import os

def test_translation_tool():
    """Simple test for the translation tool."""
    
    print("🧪 Testing Translation Tool\n")
    
    # Create test input files
    print("1. Creating test JSON files...")
    
    # Single text test
    single_test = {
        "target_language": "tamil",
        "text": "Hello, how are you today?"
    }
    
    with open("test_single.json", "w", encoding="utf-8") as f:
        json.dump(single_test, f, indent=2)
    print("✓ Created test_single.json")
    
    # Multiple texts test
    batch_test = {
        "target_language": "tamil",
        "texts": [
            "Good morning",
            "How can I help you?",
            "Thank you very much"
        ]
    }
    
    with open("test_batch.json", "w", encoding="utf-8") as f:
        json.dump(batch_test, f, indent=2)
    print("✓ Created test_batch.json")
    
    print("\n" + "="*50 + "\n")
    
    # Test the translation tool
    try:
        translator = TranslationTool()
        print("2. Testing translations...\n")
        
        # Test single text
        print("--- Single Text Translation ---")
        result = translator.translate_json("test_single.json", "output_single.json")
        print(f"Input: {single_test['text']}")
        print(f"Output: {result.get('translated_text', 'Error')}")
        print(f"Language: {single_test['target_language']}")
        
        print("\n--- Batch Translation ---")
        result = translator.translate_json("test_batch.json", "output_batch.json")
        if 'translated_texts' in result:
            for i, (original, translated) in enumerate(zip(batch_test['texts'], result['translated_texts'])):
                print(f"{i+1}. {original} → {translated}")
        else:
            print(f"Error: {result}")
        
        print("\n" + "="*50 + "\n")
        print("3. Generated files:")
        files = ["test_single.json", "test_batch.json", "output_single.json", "output_batch.json"]
        for file in files:
            if os.path.exists(file):
                print(f"✓ {file}")
            else:
                print(f"✗ {file} (not found)")
        
        print(f"\n📁 Files saved in: {os.getcwd()}")
        print("🎉 Test completed!")
        
    except Exception as e:
        print(f"❌ Error during testing: {str(e)}")
        print("\n🔧 Make sure:")
        print("- Your Gemini API key is set in utils/config.py")
        print("- All required packages are installed")
        print("- Your internet connection is working")

if __name__ == "__main__":
    test_translation_tool()