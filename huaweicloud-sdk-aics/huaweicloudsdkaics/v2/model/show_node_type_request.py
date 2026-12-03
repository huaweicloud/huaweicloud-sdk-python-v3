# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowNodeTypeRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'node_type_id': 'str'
    }

    attribute_map = {
        'node_type_id': 'node_type_id'
    }

    def __init__(self, node_type_id=None):
        r"""ShowNodeTypeRequest

        The model defined in huaweicloud sdk

        :param node_type_id: **参数解释**: 节点规格标识，用于唯一标识一个节点规格。 **约束限制**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **取值范围**: 例如：aics.a5-e.8.server。可通过查询节点规格列表获取。 **默认取值**: 不涉及。 
        :type node_type_id: str
        """
        
        

        self._node_type_id = None
        self.discriminator = None

        self.node_type_id = node_type_id

    @property
    def node_type_id(self):
        r"""Gets the node_type_id of this ShowNodeTypeRequest.

        **参数解释**: 节点规格标识，用于唯一标识一个节点规格。 **约束限制**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **取值范围**: 例如：aics.a5-e.8.server。可通过查询节点规格列表获取。 **默认取值**: 不涉及。 

        :return: The node_type_id of this ShowNodeTypeRequest.
        :rtype: str
        """
        return self._node_type_id

    @node_type_id.setter
    def node_type_id(self, node_type_id):
        r"""Sets the node_type_id of this ShowNodeTypeRequest.

        **参数解释**: 节点规格标识，用于唯一标识一个节点规格。 **约束限制**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **取值范围**: 例如：aics.a5-e.8.server。可通过查询节点规格列表获取。 **默认取值**: 不涉及。 

        :param node_type_id: The node_type_id of this ShowNodeTypeRequest.
        :type node_type_id: str
        """
        self._node_type_id = node_type_id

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
        if not isinstance(other, ShowNodeTypeRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
