# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowHypernodeTypeResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'id': 'str',
        'family': 'str',
        'arch': 'ArchEnum',
        'generation': 'GenerationEnum',
        'hypernode_form': 'str',
        'product_info': 'ProductInfo',
        'node_info': 'NodeInfo',
        'npu_info': 'NpuInfo',
        'network_info': 'NetworkInfo',
        'volume_info': 'VolumeInfo',
        'status': 'HypernodeTypeStatusEnum'
    }

    attribute_map = {
        'id': 'id',
        'family': 'family',
        'arch': 'arch',
        'generation': 'generation',
        'hypernode_form': 'hypernode_form',
        'product_info': 'product_info',
        'node_info': 'node_info',
        'npu_info': 'npu_info',
        'network_info': 'network_info',
        'volume_info': 'volume_info',
        'status': 'status'
    }

    def __init__(self, id=None, family=None, arch=None, generation=None, hypernode_form=None, product_info=None, node_info=None, npu_info=None, network_info=None, volume_info=None, status=None):
        r"""ShowHypernodeTypeResponse

        The model defined in huaweicloud sdk

        :param id: **参数解释**: 超节点规格标识，用于唯一标识一个超节点规格。创建超节点时需指定此标识来选择对应的规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type id: str
        :param family: **参数解释**: 规格族名称，用于标识超节点所属的规格族。同一规格族下的超节点具有相似的硬件配置特征。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type family: str
        :param arch: 
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        :param generation: 
        :type generation: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        :param hypernode_form: **参数解释**: 超节点规格形态，用于区分PC16和A5-1D-POD。 **取值范围**:  - superpod: A5-1D-POD形态 - basepod: PC16形态 
        :type hypernode_form: str
        :param product_info: 
        :type product_info: :class:`huaweicloudsdkaics.v2.ProductInfo`
        :param node_info: 
        :type node_info: :class:`huaweicloudsdkaics.v2.NodeInfo`
        :param npu_info: 
        :type npu_info: :class:`huaweicloudsdkaics.v2.NpuInfo`
        :param network_info: 
        :type network_info: :class:`huaweicloudsdkaics.v2.NetworkInfo`
        :param volume_info: 
        :type volume_info: :class:`huaweicloudsdkaics.v2.VolumeInfo`
        :param status: 
        :type status: :class:`huaweicloudsdkaics.v2.HypernodeTypeStatusEnum`
        """
        
        super().__init__()

        self._id = None
        self._family = None
        self._arch = None
        self._generation = None
        self._hypernode_form = None
        self._product_info = None
        self._node_info = None
        self._npu_info = None
        self._network_info = None
        self._volume_info = None
        self._status = None
        self.discriminator = None

        if id is not None:
            self.id = id
        if family is not None:
            self.family = family
        if arch is not None:
            self.arch = arch
        if generation is not None:
            self.generation = generation
        if hypernode_form is not None:
            self.hypernode_form = hypernode_form
        if product_info is not None:
            self.product_info = product_info
        if node_info is not None:
            self.node_info = node_info
        if npu_info is not None:
            self.npu_info = npu_info
        if network_info is not None:
            self.network_info = network_info
        if volume_info is not None:
            self.volume_info = volume_info
        if status is not None:
            self.status = status

    @property
    def id(self):
        r"""Gets the id of this ShowHypernodeTypeResponse.

        **参数解释**: 超节点规格标识，用于唯一标识一个超节点规格。创建超节点时需指定此标识来选择对应的规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The id of this ShowHypernodeTypeResponse.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ShowHypernodeTypeResponse.

        **参数解释**: 超节点规格标识，用于唯一标识一个超节点规格。创建超节点时需指定此标识来选择对应的规格。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param id: The id of this ShowHypernodeTypeResponse.
        :type id: str
        """
        self._id = id

    @property
    def family(self):
        r"""Gets the family of this ShowHypernodeTypeResponse.

        **参数解释**: 规格族名称，用于标识超节点所属的规格族。同一规格族下的超节点具有相似的硬件配置特征。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The family of this ShowHypernodeTypeResponse.
        :rtype: str
        """
        return self._family

    @family.setter
    def family(self, family):
        r"""Sets the family of this ShowHypernodeTypeResponse.

        **参数解释**: 规格族名称，用于标识超节点所属的规格族。同一规格族下的超节点具有相似的硬件配置特征。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param family: The family of this ShowHypernodeTypeResponse.
        :type family: str
        """
        self._family = family

    @property
    def arch(self):
        r"""Gets the arch of this ShowHypernodeTypeResponse.

        :return: The arch of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this ShowHypernodeTypeResponse.

        :param arch: The arch of this ShowHypernodeTypeResponse.
        :type arch: :class:`huaweicloudsdkaics.v2.ArchEnum`
        """
        self._arch = arch

    @property
    def generation(self):
        r"""Gets the generation of this ShowHypernodeTypeResponse.

        :return: The generation of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        """
        return self._generation

    @generation.setter
    def generation(self, generation):
        r"""Sets the generation of this ShowHypernodeTypeResponse.

        :param generation: The generation of this ShowHypernodeTypeResponse.
        :type generation: :class:`huaweicloudsdkaics.v2.GenerationEnum`
        """
        self._generation = generation

    @property
    def hypernode_form(self):
        r"""Gets the hypernode_form of this ShowHypernodeTypeResponse.

        **参数解释**: 超节点规格形态，用于区分PC16和A5-1D-POD。 **取值范围**:  - superpod: A5-1D-POD形态 - basepod: PC16形态 

        :return: The hypernode_form of this ShowHypernodeTypeResponse.
        :rtype: str
        """
        return self._hypernode_form

    @hypernode_form.setter
    def hypernode_form(self, hypernode_form):
        r"""Sets the hypernode_form of this ShowHypernodeTypeResponse.

        **参数解释**: 超节点规格形态，用于区分PC16和A5-1D-POD。 **取值范围**:  - superpod: A5-1D-POD形态 - basepod: PC16形态 

        :param hypernode_form: The hypernode_form of this ShowHypernodeTypeResponse.
        :type hypernode_form: str
        """
        self._hypernode_form = hypernode_form

    @property
    def product_info(self):
        r"""Gets the product_info of this ShowHypernodeTypeResponse.

        :return: The product_info of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.ProductInfo`
        """
        return self._product_info

    @product_info.setter
    def product_info(self, product_info):
        r"""Sets the product_info of this ShowHypernodeTypeResponse.

        :param product_info: The product_info of this ShowHypernodeTypeResponse.
        :type product_info: :class:`huaweicloudsdkaics.v2.ProductInfo`
        """
        self._product_info = product_info

    @property
    def node_info(self):
        r"""Gets the node_info of this ShowHypernodeTypeResponse.

        :return: The node_info of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.NodeInfo`
        """
        return self._node_info

    @node_info.setter
    def node_info(self, node_info):
        r"""Sets the node_info of this ShowHypernodeTypeResponse.

        :param node_info: The node_info of this ShowHypernodeTypeResponse.
        :type node_info: :class:`huaweicloudsdkaics.v2.NodeInfo`
        """
        self._node_info = node_info

    @property
    def npu_info(self):
        r"""Gets the npu_info of this ShowHypernodeTypeResponse.

        :return: The npu_info of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.NpuInfo`
        """
        return self._npu_info

    @npu_info.setter
    def npu_info(self, npu_info):
        r"""Sets the npu_info of this ShowHypernodeTypeResponse.

        :param npu_info: The npu_info of this ShowHypernodeTypeResponse.
        :type npu_info: :class:`huaweicloudsdkaics.v2.NpuInfo`
        """
        self._npu_info = npu_info

    @property
    def network_info(self):
        r"""Gets the network_info of this ShowHypernodeTypeResponse.

        :return: The network_info of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.NetworkInfo`
        """
        return self._network_info

    @network_info.setter
    def network_info(self, network_info):
        r"""Sets the network_info of this ShowHypernodeTypeResponse.

        :param network_info: The network_info of this ShowHypernodeTypeResponse.
        :type network_info: :class:`huaweicloudsdkaics.v2.NetworkInfo`
        """
        self._network_info = network_info

    @property
    def volume_info(self):
        r"""Gets the volume_info of this ShowHypernodeTypeResponse.

        :return: The volume_info of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.VolumeInfo`
        """
        return self._volume_info

    @volume_info.setter
    def volume_info(self, volume_info):
        r"""Sets the volume_info of this ShowHypernodeTypeResponse.

        :param volume_info: The volume_info of this ShowHypernodeTypeResponse.
        :type volume_info: :class:`huaweicloudsdkaics.v2.VolumeInfo`
        """
        self._volume_info = volume_info

    @property
    def status(self):
        r"""Gets the status of this ShowHypernodeTypeResponse.

        :return: The status of this ShowHypernodeTypeResponse.
        :rtype: :class:`huaweicloudsdkaics.v2.HypernodeTypeStatusEnum`
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ShowHypernodeTypeResponse.

        :param status: The status of this ShowHypernodeTypeResponse.
        :type status: :class:`huaweicloudsdkaics.v2.HypernodeTypeStatusEnum`
        """
        self._status = status

    def to_dict(self):
        import warnings
        warnings.warn("ShowHypernodeTypeResponse.to_dict() is deprecated and no longer maintained, "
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
        if not isinstance(other, ShowHypernodeTypeResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
