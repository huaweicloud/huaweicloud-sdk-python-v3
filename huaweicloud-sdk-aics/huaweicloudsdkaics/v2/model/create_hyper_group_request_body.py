# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateHyperGroupRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'cluster_id': 'str'
    }

    attribute_map = {
        'name': 'name',
        'cluster_id': 'cluster_id'
    }

    def __init__(self, name=None, cluster_id=None):
        r"""CreateHyperGroupRequestBody

        The model defined in huaweicloud sdk

        :param name: **参数解释**: 超节点组名称。 **约束限制**: 同一集群下不可重复；只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **取值范围**: 长度1-64。 
        :type name: str
        :param cluster_id: **参数解释**: 超节点组所属集群的 UUID。 **约束限制**: 集群必须存在且属于当前项目。 **取值范围**: UUID格式。 
        :type cluster_id: str
        """
        
        

        self._name = None
        self._cluster_id = None
        self.discriminator = None

        self.name = name
        self.cluster_id = cluster_id

    @property
    def name(self):
        r"""Gets the name of this CreateHyperGroupRequestBody.

        **参数解释**: 超节点组名称。 **约束限制**: 同一集群下不可重复；只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **取值范围**: 长度1-64。 

        :return: The name of this CreateHyperGroupRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateHyperGroupRequestBody.

        **参数解释**: 超节点组名称。 **约束限制**: 同一集群下不可重复；只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **取值范围**: 长度1-64。 

        :param name: The name of this CreateHyperGroupRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this CreateHyperGroupRequestBody.

        **参数解释**: 超节点组所属集群的 UUID。 **约束限制**: 集群必须存在且属于当前项目。 **取值范围**: UUID格式。 

        :return: The cluster_id of this CreateHyperGroupRequestBody.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this CreateHyperGroupRequestBody.

        **参数解释**: 超节点组所属集群的 UUID。 **约束限制**: 集群必须存在且属于当前项目。 **取值范围**: UUID格式。 

        :param cluster_id: The cluster_id of this CreateHyperGroupRequestBody.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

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
        if not isinstance(other, CreateHyperGroupRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
