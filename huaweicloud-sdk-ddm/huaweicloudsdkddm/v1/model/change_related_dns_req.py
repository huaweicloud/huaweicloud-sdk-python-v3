# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ChangeRelatedDnsReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'source_dn_ids': 'list[str]',
        'destination_dn_ids': 'list[str]'
    }

    attribute_map = {
        'source_dn_ids': 'source_dn_ids',
        'destination_dn_ids': 'destination_dn_ids'
    }

    def __init__(self, source_dn_ids=None, destination_dn_ids=None):
        r"""ChangeRelatedDnsReq

        The model defined in huaweicloud sdk

        :param source_dn_ids: **参数解释**：  源DN实例ID列表，此参数是DN实例的唯一标识。  **约束限制**：  不涉及。  **取值范围**：  列表内的值只能由英文字母、数字组成，后缀为in01，长度为36个字符。  **默认取值**：  不涉及。
        :type source_dn_ids: list[str]
        :param destination_dn_ids: **参数解释**：  目标DN实例ID列表，此参数是DN实例的唯一标识。  **约束限制**：  不涉及。  **取值范围**：  列表内的值只能由英文字母、数字组成，后缀为in01，长度为36个字符。  **默认取值**：  不涉及。
        :type destination_dn_ids: list[str]
        """
        
        

        self._source_dn_ids = None
        self._destination_dn_ids = None
        self.discriminator = None

        self.source_dn_ids = source_dn_ids
        self.destination_dn_ids = destination_dn_ids

    @property
    def source_dn_ids(self):
        r"""Gets the source_dn_ids of this ChangeRelatedDnsReq.

        **参数解释**：  源DN实例ID列表，此参数是DN实例的唯一标识。  **约束限制**：  不涉及。  **取值范围**：  列表内的值只能由英文字母、数字组成，后缀为in01，长度为36个字符。  **默认取值**：  不涉及。

        :return: The source_dn_ids of this ChangeRelatedDnsReq.
        :rtype: list[str]
        """
        return self._source_dn_ids

    @source_dn_ids.setter
    def source_dn_ids(self, source_dn_ids):
        r"""Sets the source_dn_ids of this ChangeRelatedDnsReq.

        **参数解释**：  源DN实例ID列表，此参数是DN实例的唯一标识。  **约束限制**：  不涉及。  **取值范围**：  列表内的值只能由英文字母、数字组成，后缀为in01，长度为36个字符。  **默认取值**：  不涉及。

        :param source_dn_ids: The source_dn_ids of this ChangeRelatedDnsReq.
        :type source_dn_ids: list[str]
        """
        self._source_dn_ids = source_dn_ids

    @property
    def destination_dn_ids(self):
        r"""Gets the destination_dn_ids of this ChangeRelatedDnsReq.

        **参数解释**：  目标DN实例ID列表，此参数是DN实例的唯一标识。  **约束限制**：  不涉及。  **取值范围**：  列表内的值只能由英文字母、数字组成，后缀为in01，长度为36个字符。  **默认取值**：  不涉及。

        :return: The destination_dn_ids of this ChangeRelatedDnsReq.
        :rtype: list[str]
        """
        return self._destination_dn_ids

    @destination_dn_ids.setter
    def destination_dn_ids(self, destination_dn_ids):
        r"""Sets the destination_dn_ids of this ChangeRelatedDnsReq.

        **参数解释**：  目标DN实例ID列表，此参数是DN实例的唯一标识。  **约束限制**：  不涉及。  **取值范围**：  列表内的值只能由英文字母、数字组成，后缀为in01，长度为36个字符。  **默认取值**：  不涉及。

        :param destination_dn_ids: The destination_dn_ids of this ChangeRelatedDnsReq.
        :type destination_dn_ids: list[str]
        """
        self._destination_dn_ids = destination_dn_ids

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
        if not isinstance(other, ChangeRelatedDnsReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
