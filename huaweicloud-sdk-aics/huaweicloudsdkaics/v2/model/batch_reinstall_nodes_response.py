# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchReinstallNodesResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'batch_id': 'str',
        'operations': 'list[Operation]'
    }

    attribute_map = {
        'batch_id': 'batch_id',
        'operations': 'operations'
    }

    def __init__(self, batch_id=None, operations=None):
        r"""BatchReinstallNodesResponse

        The model defined in huaweicloud sdk

        :param batch_id: **参数解释** : 批量操作的ID。 **取值范围** : 不涉及。 
        :type batch_id: str
        :param operations: **参数解释** : 操作列表。 **取值范围** : 不涉及。 
        :type operations: list[:class:`huaweicloudsdkaics.v2.Operation`]
        """
        
        super().__init__()

        self._batch_id = None
        self._operations = None
        self.discriminator = None

        if batch_id is not None:
            self.batch_id = batch_id
        if operations is not None:
            self.operations = operations

    @property
    def batch_id(self):
        r"""Gets the batch_id of this BatchReinstallNodesResponse.

        **参数解释** : 批量操作的ID。 **取值范围** : 不涉及。 

        :return: The batch_id of this BatchReinstallNodesResponse.
        :rtype: str
        """
        return self._batch_id

    @batch_id.setter
    def batch_id(self, batch_id):
        r"""Sets the batch_id of this BatchReinstallNodesResponse.

        **参数解释** : 批量操作的ID。 **取值范围** : 不涉及。 

        :param batch_id: The batch_id of this BatchReinstallNodesResponse.
        :type batch_id: str
        """
        self._batch_id = batch_id

    @property
    def operations(self):
        r"""Gets the operations of this BatchReinstallNodesResponse.

        **参数解释** : 操作列表。 **取值范围** : 不涉及。 

        :return: The operations of this BatchReinstallNodesResponse.
        :rtype: list[:class:`huaweicloudsdkaics.v2.Operation`]
        """
        return self._operations

    @operations.setter
    def operations(self, operations):
        r"""Sets the operations of this BatchReinstallNodesResponse.

        **参数解释** : 操作列表。 **取值范围** : 不涉及。 

        :param operations: The operations of this BatchReinstallNodesResponse.
        :type operations: list[:class:`huaweicloudsdkaics.v2.Operation`]
        """
        self._operations = operations

    def to_dict(self):
        import warnings
        warnings.warn("BatchReinstallNodesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, BatchReinstallNodesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
