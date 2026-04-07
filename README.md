# CalcBot Pro - Professional Math Solver

A powerful AI-powered math calculator that can solve everything from basic arithmetic to quadratic equations.

## Features

- **Basic Math**: Addition, subtraction, multiplication, division
- **Advanced**: Powers, factorial, square roots, logarithms
- **Trigonometry**: sin, cos, tan functions
- **Algebra**: Linear and quadratic equations
- **Smart**: Handles complex expressions automatically

## Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd calcbot-pro
   ```

2. **Install dependencies**
   ```bash
   pip install openai python-dotenv
   ```

3. **Get API Key**
   - Sign up at [Groq Console](https://console.groq.com/keys)
   - Get your free API key

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env and add your API key:
   GROQ_API_KEY=your_actual_groq_key_here
   ```

5. **Run the bot**
   ```bash
   python main.py
   ```

## Usage Examples

```
You: 25!
Bot: 15511210043330985984000000

You: solve this equation x^2-4
Bot: x = 2.0000 or -2.0000

You: sqrt(16)
Bot: 4.0

You: 2^3
Bot: 8
```

## Requirements

- Python 3.7+
- Groq API key (free tier available)
- OpenAI Python package
- python-dotenv

## License

MIT License - feel free to use and modify!
