# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeResponseBodyMarketInfo:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'charging_mode': 'str',
        'order_id': 'str'
    }

    attribute_map = {
        'charging_mode': 'charging_mode',
        'order_id': 'order_id'
    }

    def __init__(self, charging_mode=None, order_id=None):
        r"""NodeResponseBodyMarketInfo

        The model defined in huaweicloud sdk

        :param charging_mode: **参数解释**: 付费类型。 **取值范围**:  - prePaid：包周期付费。 - postPaid: 按需付费。 
        :type charging_mode: str
        :param order_id: **参数解释** : 订单ID。 **取值范围** : 长度1-128，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type order_id: str
        """
        
        

        self._charging_mode = None
        self._order_id = None
        self.discriminator = None

        if charging_mode is not None:
            self.charging_mode = charging_mode
        if order_id is not None:
            self.order_id = order_id

    @property
    def charging_mode(self):
        r"""Gets the charging_mode of this NodeResponseBodyMarketInfo.

        **参数解释**: 付费类型。 **取值范围**:  - prePaid：包周期付费。 - postPaid: 按需付费。 

        :return: The charging_mode of this NodeResponseBodyMarketInfo.
        :rtype: str
        """
        return self._charging_mode

    @charging_mode.setter
    def charging_mode(self, charging_mode):
        r"""Sets the charging_mode of this NodeResponseBodyMarketInfo.

        **参数解释**: 付费类型。 **取值范围**:  - prePaid：包周期付费。 - postPaid: 按需付费。 

        :param charging_mode: The charging_mode of this NodeResponseBodyMarketInfo.
        :type charging_mode: str
        """
        self._charging_mode = charging_mode

    @property
    def order_id(self):
        r"""Gets the order_id of this NodeResponseBodyMarketInfo.

        **参数解释** : 订单ID。 **取值范围** : 长度1-128，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The order_id of this NodeResponseBodyMarketInfo.
        :rtype: str
        """
        return self._order_id

    @order_id.setter
    def order_id(self, order_id):
        r"""Sets the order_id of this NodeResponseBodyMarketInfo.

        **参数解释** : 订单ID。 **取值范围** : 长度1-128，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param order_id: The order_id of this NodeResponseBodyMarketInfo.
        :type order_id: str
        """
        self._order_id = order_id

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, NodeResponseBodyMarketInfo):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
