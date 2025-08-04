"""
Simple FAQ Chatbot for E-commerce Store
Handles basic customer questions with predefined responses
"""

import re
from typing import Dict, List, Tuple

class FAQChatbot:
    def __init__(self):
        self.faqs = {
            # Shipping & Delivery
            "shipping": {
                "keywords": ["ship", "deliver", "shipping", "delivery", "when will", "how long", "arrive"],
                "response": "We offer free shipping on all orders! Standard delivery takes 3-5 business days. Express shipping (1-2 days) is available for an additional fee."
            },
            "tracking": {
                "keywords": ["track", "tracking", "order status", "where is my order"],
                "response": "You can track your order by logging into your account and visiting the 'My Orders' section. You'll find tracking information there once your order ships."
            },
            
            # Returns & Refunds
            "returns": {
                "keywords": ["return", "refund", "exchange", "money back", "cancel order"],
                "response": "We accept returns within 30 days of purchase. Items must be in original condition. Visit your account to initiate a return or contact our support team."
            },
            
            # Payment
            "payment": {
                "keywords": ["payment", "pay", "credit card", "billing", "charge"],
                "response": "We accept all major credit cards, debit cards, and PayPal. All payments are processed securely with SSL encryption."
            },
            
            # Account & Login
            "account": {
                "keywords": ["account", "login", "password", "sign up", "register", "profile"],
                "response": "You can create an account by clicking 'Register' in the top menu. If you're having trouble logging in, use the 'Forgot Password' link or contact support."
            },
            
            # Products
            "products": {
                "keywords": ["product", "item", "stock", "available", "out of stock", "inventory"],
                "response": "You can browse our full product catalog using the search and filter options. If an item is out of stock, you can sign up for restock notifications."
            },
            
            # Cart & Checkout
            "cart": {
                "keywords": ["cart", "checkout", "add to cart", "purchase", "buy"],
                "response": "Add items to your cart and proceed to checkout when ready. You'll need to create an account or login to complete your purchase."
            },
            
            # Contact & Support
            "support": {
                "keywords": ["help", "support", "contact", "customer service", "problem", "issue"],
                "response": "Our customer support team is here to help! You can reach us through the contact form or email support@estore.com. We typically respond within 24 hours."
            },
            
            # Pricing
            "pricing": {
                "keywords": ["price", "cost", "discount", "sale", "coupon", "promo"],
                "response": "Our prices are competitive and we regularly offer sales and promotions. Sign up for our newsletter to get notified about special deals and discounts."
            },
            
            # Store Hours
            "hours": {
                "keywords": ["hours", "open", "closed", "business hours", "store hours"],
                "response": "Our online store is available 24/7! You can shop anytime. Our customer support team is available Monday-Friday 9 AM to 6 PM EST."
            },
            
            # Technical Issues
            "technical": {
                "keywords": ["error", "bug", "not working", "broken", "problem", "issue", "website", "site"],
                "response": "If you're experiencing technical issues with our website, please try refreshing the page or clearing your browser cache. If the problem persists, contact our technical support team."
            }
        }
        
        self.greetings = ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]
        self.greeting_response = "Hello! I'm here to help answer your questions about our store. What can I help you with today?"
        
        self.fallback_response = "I'm not sure about that specific question. For detailed assistance, please contact our customer support team at support@estore.com or use the contact form."

    def get_response(self, user_message: str) -> str:
        """
        Get chatbot response based on user message
        """
        user_message = user_message.lower().strip()
        
        # Check for greetings
        if any(greeting in user_message for greeting in self.greetings):
            return self.greeting_response
        
        # Check for FAQ matches
        best_match = self._find_best_match(user_message)
        if best_match:
            return best_match
        
        return self.fallback_response
    
    def _find_best_match(self, user_message: str) -> str:
        """
        Find the best matching FAQ response
        """
        scores = {}
        
        for category, faq_data in self.faqs.items():
            score = 0
            for keyword in faq_data["keywords"]:
                if keyword in user_message:
                    score += 1
                # Check for partial matches
                if any(word in user_message for word in keyword.split()):
                    score += 0.5
            
            if score > 0:
                scores[category] = score
        
        if scores:
            best_category = max(scores, key=scores.get)
            return self.faqs[best_category]["response"]
        
        return None
    
    def get_suggested_questions(self) -> List[str]:
        """
        Get a list of suggested questions users can ask
        """
        return [
            "How long does shipping take?",
            "How can I track my order?",
            "What is your return policy?",
            "What payment methods do you accept?",
            "How do I create an account?",
            "How do I contact customer support?",
            "Are there any current promotions?"
        ]