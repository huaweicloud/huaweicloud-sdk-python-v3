# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowHypernodeTypeRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'hypernode_type_id': 'str'
    }

    attribute_map = {
        'hypernode_type_id': 'hypernode_type_id'
    }

    def __init__(self, hypernode_type_id=None):
        r"""ShowHypernodeTypeRequest

        The model defined in huaweicloud sdk

        :param hypernode_type_id: **参数解释**: 超节点规格标识，用于唯一标识一个超节点规格。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。可通过查询超节点规格列表获取。 **默认取值**: 不涉及。 
        :type hypernode_type_id: str
        """
        
        

        self._hypernode_type_id = None
        self.discriminator = None

        self.hypernode_type_id = hypernode_type_id

    @property
    def hypernode_type_id(self):
        r"""Gets the hypernode_type_id of this ShowHypernodeTypeRequest.

        **参数解释**: 超节点规格标识，用于唯一标识一个超节点规格。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过查询超节点规格列表获取。 **默认取值**: 不涉及。 

        :return: The hypernode_type_id of this ShowHypernodeTypeRequest.
        :rtype: str
        """
        return self._hypernode_type_id

    @hypernode_type_id.setter
    def hypernode_type_id(self, hypernode_type_id):
        r"""Sets the hypernode_type_id of this ShowHypernodeTypeRequest.

        **参数解释**: 超节点规格标识，用于唯一标识一个超节点规格。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。可通过查询超节点规格列表获取。 **默认取值**: 不涉及。 

        :param hypernode_type_id: The hypernode_type_id of this ShowHypernodeTypeRequest.
        :type hypernode_type_id: str
        """
        self._hypernode_type_id = hypernode_type_id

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
        if not isinstance(other, ShowHypernodeTypeRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
