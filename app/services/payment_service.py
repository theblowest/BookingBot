import stripe
import asyncio
from app.core.config import settings

stripe.api_key = settings.STRIPE_API_KEY

async def create_checkout_session(booking_id: int, amount_rub: int = 1000):
    """
    Creates a Stripe checkout session and returns the URL.
    booking_id: Booking ID (passed in metadata to identify what the payment is for)
    amount_rub: Price in rubles (Stripe accepts cents, so * 100)
    """
    try:
        session = await asyncio.to_thread(
            stripe.checkout.Session.create,
            payment_method_types=['card'],
            line_items=[{
                'price_data': {
                    'currency': 'rub', 
                    'product_data': {
                        'name': f'Booking #{booking_id}',
                    },
                    'unit_amount': amount_rub * 100,  
                },
                'quantity': 1,
            }],
            mode='payment',
            success_url=f"https://t.me/{settings.BOT_TOKEN.split(':')[0]}",
            cancel_url=f"https://t.me/{settings.BOT_TOKEN.split(':')[0]}",
            metadata={"booking_id": str(booking_id)}
        )
        return session.url
    except Exception as e:
        print(f"Stripe error: {e}")
        return None
