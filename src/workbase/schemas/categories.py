from workbase.core.base_models.models import Categories
from workbase.core.base_models.mixins import TimeStampModel, ID
from workbase.schemas.tickets import TicketsPublic

class CategoriesPublic(Categories, TimeStampModel, ID):
    tickets: list['TicketsPublic']