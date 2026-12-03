# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateHypernodeResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'order_id': 'str',
        'batch_id': 'str'
    }

    attribute_map = {
        'order_id': 'order_id',
        'batch_id': 'batch_id'
    }

    def __init__(self, order_id=None, batch_id=None):
        r"""CreateHypernodeResponse

        The model defined in huaweicloud sdk

        :param order_id: **参数解释**: 订单ID。包周期（prePaid）创建时返回CBC订单号；按需（postPaid）无CBC订单号，不返回该字段。 **取值范围**: 不涉及。 
        :type order_id: str
        :param batch_id: **参数解释**: 创建任务的ID。该任务ID在租户完成付款之后，才能在operation接口中查询。 **取值范围**: 不涉及。 
        :type batch_id: str
        """
        
        super().__init__()

        self._order_id = None
        self._batch_id = None
        self.discriminator = None

        if order_id is not None:
            self.order_id = order_id
        if batch_id is not None:
            self.batch_id = batch_id

    @property
    def order_id(self):
        r"""Gets the order_id of this CreateHypernodeResponse.

        **参数解释**: 订单ID。包周期（prePaid）创建时返回CBC订单号；按需（postPaid）无CBC订单号，不返回该字段。 **取值范围**: 不涉及。 

        :return: The order_id of this CreateHypernodeResponse.
        :rtype: str
        """
        return self._order_id

    @order_id.setter
    def order_id(self, order_id):
        r"""Sets the order_id of this CreateHypernodeResponse.

        **参数解释**: 订单ID。包周期（prePaid）创建时返回CBC订单号；按需（postPaid）无CBC订单号，不返回该字段。 **取值范围**: 不涉及。 

        :param order_id: The order_id of this CreateHypernodeResponse.
        :type order_id: str
        """
        self._order_id = order_id

    @property
    def batch_id(self):
        r"""Gets the batch_id of this CreateHypernodeResponse.

        **参数解释**: 创建任务的ID。该任务ID在租户完成付款之后，才能在operation接口中查询。 **取值范围**: 不涉及。 

        :return: The batch_id of this CreateHypernodeResponse.
        :rtype: str
        """
        return self._batch_id

    @batch_id.setter
    def batch_id(self, batch_id):
        r"""Sets the batch_id of this CreateHypernodeResponse.

        **参数解释**: 创建任务的ID。该任务ID在租户完成付款之后，才能在operation接口中查询。 **取值范围**: 不涉及。 

        :param batch_id: The batch_id of this CreateHypernodeResponse.
        :type batch_id: str
        """
        self._batch_id = batch_id

    def to_dict(self):
        import warnings
        warnings.warn("CreateHypernodeResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, CreateHypernodeResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
