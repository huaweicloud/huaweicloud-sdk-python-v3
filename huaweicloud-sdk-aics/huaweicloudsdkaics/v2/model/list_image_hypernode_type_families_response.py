# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListImageHypernodeTypeFamiliesResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'page_info': 'PageInfo',
        'hypernode_type_families': 'list[str]'
    }

    attribute_map = {
        'page_info': 'page_info',
        'hypernode_type_families': 'hypernode_type_families'
    }

    def __init__(self, page_info=None, hypernode_type_families=None):
        r"""ListImageHypernodeTypeFamiliesResponse

        The model defined in huaweicloud sdk

        :param page_info: 
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        :param hypernode_type_families: **参数解释**: 镜像支持的超节点规格族列表。该参数用于描述镜像可运行的超节点规格族名称，影响镜像的适用范围。 **约束限制**: 不涉及。 **取值范围**: 列表长度取决于实际关联的规格族数量。 **默认取值**: 不涉及，以实际关联的数量为准。 
        :type hypernode_type_families: list[str]
        """
        
        super().__init__()

        self._page_info = None
        self._hypernode_type_families = None
        self.discriminator = None

        if page_info is not None:
            self.page_info = page_info
        if hypernode_type_families is not None:
            self.hypernode_type_families = hypernode_type_families

    @property
    def page_info(self):
        r"""Gets the page_info of this ListImageHypernodeTypeFamiliesResponse.

        :return: The page_info of this ListImageHypernodeTypeFamiliesResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        return self._page_info

    @page_info.setter
    def page_info(self, page_info):
        r"""Sets the page_info of this ListImageHypernodeTypeFamiliesResponse.

        :param page_info: The page_info of this ListImageHypernodeTypeFamiliesResponse.
        :type page_info: :class:`huaweicloudsdkaics.v2.PageInfo`
        """
        self._page_info = page_info

    @property
    def hypernode_type_families(self):
        r"""Gets the hypernode_type_families of this ListImageHypernodeTypeFamiliesResponse.

        **参数解释**: 镜像支持的超节点规格族列表。该参数用于描述镜像可运行的超节点规格族名称，影响镜像的适用范围。 **约束限制**: 不涉及。 **取值范围**: 列表长度取决于实际关联的规格族数量。 **默认取值**: 不涉及，以实际关联的数量为准。 

        :return: The hypernode_type_families of this ListImageHypernodeTypeFamiliesResponse.
        :rtype: list[str]
        """
        return self._hypernode_type_families

    @hypernode_type_families.setter
    def hypernode_type_families(self, hypernode_type_families):
        r"""Sets the hypernode_type_families of this ListImageHypernodeTypeFamiliesResponse.

        **参数解释**: 镜像支持的超节点规格族列表。该参数用于描述镜像可运行的超节点规格族名称，影响镜像的适用范围。 **约束限制**: 不涉及。 **取值范围**: 列表长度取决于实际关联的规格族数量。 **默认取值**: 不涉及，以实际关联的数量为准。 

        :param hypernode_type_families: The hypernode_type_families of this ListImageHypernodeTypeFamiliesResponse.
        :type hypernode_type_families: list[str]
        """
        self._hypernode_type_families = hypernode_type_families

    def to_dict(self):
        import warnings
        warnings.warn("ListImageHypernodeTypeFamiliesResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ListImageHypernodeTypeFamiliesResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
