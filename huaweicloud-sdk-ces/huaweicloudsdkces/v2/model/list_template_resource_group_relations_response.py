# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListTemplateResourceGroupRelationsResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'resource_groups': 'list[AssociateResourceGroupResp]',
        'count': 'int'
    }

    attribute_map = {
        'resource_groups': 'resource_groups',
        'count': 'count'
    }

    def __init__(self, resource_groups=None, count=None):
        r"""ListTemplateResourceGroupRelationsResponse

        The model defined in huaweicloud sdk

        :param resource_groups: **参数解释**： 资源分组关联信息列表。 
        :type resource_groups: list[:class:`huaweicloudsdkces.v2.AssociateResourceGroupResp`]
        :param count: 资源分组总数量
        :type count: int
        """
        
        super().__init__()

        self._resource_groups = None
        self._count = None
        self.discriminator = None

        if resource_groups is not None:
            self.resource_groups = resource_groups
        if count is not None:
            self.count = count

    @property
    def resource_groups(self):
        r"""Gets the resource_groups of this ListTemplateResourceGroupRelationsResponse.

        **参数解释**： 资源分组关联信息列表。 

        :return: The resource_groups of this ListTemplateResourceGroupRelationsResponse.
        :rtype: list[:class:`huaweicloudsdkces.v2.AssociateResourceGroupResp`]
        """
        return self._resource_groups

    @resource_groups.setter
    def resource_groups(self, resource_groups):
        r"""Sets the resource_groups of this ListTemplateResourceGroupRelationsResponse.

        **参数解释**： 资源分组关联信息列表。 

        :param resource_groups: The resource_groups of this ListTemplateResourceGroupRelationsResponse.
        :type resource_groups: list[:class:`huaweicloudsdkces.v2.AssociateResourceGroupResp`]
        """
        self._resource_groups = resource_groups

    @property
    def count(self):
        r"""Gets the count of this ListTemplateResourceGroupRelationsResponse.

        资源分组总数量

        :return: The count of this ListTemplateResourceGroupRelationsResponse.
        :rtype: int
        """
        return self._count

    @count.setter
    def count(self, count):
        r"""Sets the count of this ListTemplateResourceGroupRelationsResponse.

        资源分组总数量

        :param count: The count of this ListTemplateResourceGroupRelationsResponse.
        :type count: int
        """
        self._count = count

    def to_dict(self):
        import warnings
        warnings.warn("ListTemplateResourceGroupRelationsResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListTemplateResourceGroupRelationsResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
